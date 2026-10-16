"""
Agent Tools & ReAct Execution Loop (Week 3 Curriculum)
Implements tool registry and Reason+Act execution pipeline.
"""
import ast
import operator
import re
import datetime
from typing import Dict, Any, Callable, Tuple, List, Optional


_SAFE_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def _eval_ast_node(node: ast.AST) -> float:
    if isinstance(node, ast.Expression):
        return _eval_ast_node(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.UnaryOp) and type(node.op) in _SAFE_OPERATORS:
        return _SAFE_OPERATORS[type(node.op)](_eval_ast_node(node.operand))
    if isinstance(node, ast.BinOp) and type(node.op) in _SAFE_OPERATORS:
        left = _eval_ast_node(node.left)
        right = _eval_ast_node(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > 1000:
            raise ValueError("Exponent too large.")
        return _SAFE_OPERATORS[type(node.op)](left, right)
    raise ValueError("Unsupported mathematical expression.")


class ToolRegistry:
    """
    Registry for tools that the Digital Twin agent can call.
    """
    def __init__(self):
        self._tools: Dict[str, Dict[str, Any]] = {}
        self._register_default_tools()

    def register(self, name: str, description: str, func: Callable):
        self._tools[name] = {
            "description": description,
            "func": func
        }

    def _register_default_tools(self):
        self.register(
            name="get_current_time",
            description="Returns current date and time. Input should be empty or 'now'.",
            func=lambda _: datetime.datetime.now().strftime("%A, %B %d, %Y at %I:%M %p")
        )
        self.register(
            name="calculate",
            description="Performs mathematical calculations. Input: math expression string (e.g. '24 * 7').",
            func=self._safe_calculate
        )
        self.register(
            name="check_availability",
            description="Checks Jezreal's general meeting/collaboration availability for a given day.",
            func=self._check_availability
        )

    def _safe_calculate(self, expression: str) -> str:
        # Convert caret exponentiation to Python **
        normalized = expression.replace("^", "**")
        clean_expr = re.sub(r"[^0-9+\-*/().\s]", "", normalized).strip()
        if not clean_expr:
            return "Invalid math expression."
        try:
            tree = ast.parse(clean_expr, mode="eval")
            result = _eval_ast_node(tree)
            if isinstance(result, float) and result.is_integer():
                return str(int(result))
            return str(result)
        except Exception as e:
            return f"Calculation error: {e}"

    def _check_availability(self, day: str) -> str:
        d = day.lower().strip() if day else "general"
        if "sat" in d or "sun" in d or "weekend" in d:
            return "Jezreal is open for hackathons and project reviews on weekends (10 AM - 4 PM GMT)."
        return "Jezreal is available for tech chats on weekdays after 4:00 PM GMT."

    def get_tool_descriptions(self) -> str:
        lines = []
        for name, data in self._tools.items():
            lines.append(f"- {name}: {data['description']}")
        return "\n".join(lines)

    def execute(self, tool_name: str, argument: str) -> str:
        if tool_name not in self._tools:
            return f"Error: Tool '{tool_name}' not found."
        try:
            return str(self._tools[tool_name]["func"](argument))
        except Exception as e:
            return f"Error executing tool '{tool_name}': {e}"


class ReActAgent:
    """
    Implements a lightweight ReAct loop (Thought -> Action -> Observation -> Final Answer).
    """
    def __init__(self, registry: ToolRegistry):
        self.registry = registry
        # Matches arithmetic expressions like "125 * 8", "(15 + 5) / 2", "2^10" anywhere in query
        self._math_pattern = re.compile(
            r"(\(?\d+(?:\.\d+)?\)?(?:\s*[\+\-\*/\^]\s*\(?\d+(?:\.\d+)?\)?)+)"
        )

    def detect_and_execute_tool(self, query: str) -> Tuple[bool, Optional[str], Optional[str], Optional[str]]:
        """
        Determines whether a tool is requested by rule/pattern.
        Returns: (tool_used, tool_name, tool_arg, observation)
        """
        q = query.lower()

        # Check time/date query
        if any(w in q for w in ["what time", "what date", "current time", "today's date", "what day is today"]):
            obs = self.registry.execute("get_current_time", "now")
            return True, "get_current_time", "now", obs

        # Check math calculation query anywhere in the prompt
        calc_match = self._math_pattern.search(query)
        if calc_match and (
            any(k in q for k in ["calculate", "what is", "what's", "compute", "solve", "math", "multiply", "divide", "add", "subtract"])
            or any(op in calc_match.group(1) for op in ["*", "/", "+", "^"])
        ):
            expr = calc_match.group(1).strip()
            obs = self.registry.execute("calculate", expr)
            return True, "calculate", expr, obs

        # Check schedule / availability query
        if any(w in q for w in ["availability", "schedule", "when are you free", "meet with you"]):
            obs = self.registry.execute("check_availability", query)
            return True, "check_availability", query, obs

        return False, None, None, None
