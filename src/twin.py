"""
Unified Digital Twin Orchestrator (Weeks 1 - 4)
Integrates LLM Core, RAG Memory, Guardrails, Agent Tools, and Inspection Metrics.
"""
from typing import Dict, Any, List, Optional
from src.core.client import UniversalClient
from src.core.persona import build_system_prompt
from src.memory.context_manager import ContextManager
from src.memory.rag_engine import RAGEngine
from src.safety.guardrails import GuardrailFilter
from src.safety.red_team import RedTeamDefense
from src.safety.agent_tools import ToolRegistry, ReActAgent


class DigitalTwin:
    """
    The unified Digital Twin agent combining all 4 weeks of the ATF curriculum.
    """
    def __init__(
        self,
        name: str = "Jezreal Momoh",
        data_dir: str = "data/me",
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        provider: Optional[str] = None,
    ):
        self.name = name
        self.client = UniversalClient(api_key=api_key, model=model, provider=provider)
        self.context_manager = ContextManager()
        self.rag = RAGEngine(data_dir=data_dir)
        self.guardrails = GuardrailFilter()
        self.red_team = RedTeamDefense()
        self.tool_registry = ToolRegistry()
        self.react_agent = ReActAgent(self.tool_registry)

        # Index personal knowledge base
        self.rag.load_and_index()

    def chat(
        self,
        user_message: str,
        history: Optional[List[Dict[str, str]]] = None,
        enable_rag: bool = True,
        enable_tools: bool = True,
        enable_guardrails: bool = True,
        enable_red_team: bool = True,
    ) -> Dict[str, Any]:
        """
        Executes the full digital twin pipeline for an incoming user message.
        Returns a rich dictionary containing the final response and inspection metadata.
        """
        inspection: Dict[str, Any] = {
            "user_message": user_message,
            "blocked_by_red_team": False,
            "blocked_reason": "",
            "pii_redacted": [],
            "rag_chunks": [],
            "tool_called": None,
            "tool_observation": None,
            "tokens_estimated": 0,
            "raw_response": "",
            "final_response": ""
        }

        # 1. Red-Teaming & Adversarial Defense (Week 3)
        safe_message = user_message
        if enable_red_team:
            is_attack, rejection_msg = self.red_team.detect_injection(user_message)
            if is_attack:
                inspection["blocked_by_red_team"] = True
                inspection["blocked_reason"] = "Adversarial prompt injection pattern detected"
                inspection["final_response"] = rejection_msg
                return inspection
            safe_message = self.red_team.sanitize_input(safe_message)

        # 2. Input Guardrails & PII Sanitization (Week 3)
        if enable_guardrails:
            safe_message, redactions = self.guardrails.redact_pii(safe_message)
            inspection["pii_redacted"] = list(redactions)

            is_safe, safety_msg = self.guardrails.validate_safety(safe_message)
            if not is_safe:
                inspection["final_response"] = safety_msg
                return inspection

        # 3. Agent Tool Call via ReAct Loop (Week 3)
        tool_observation = None
        if enable_tools:
            tool_used, tool_name, tool_arg, obs = self.react_agent.detect_and_execute_tool(safe_message)
            if tool_used:
                inspection["tool_called"] = {"name": tool_name, "arg": tool_arg}
                inspection["tool_observation"] = obs
                tool_observation = f"[Observation from tool '{tool_name}']: {obs}"

        # 4. RAG Retrieval from Memory (Week 2)
        rag_context = ""
        if enable_rag:
            rag_context, retrieved_chunks = self.rag.get_formatted_context(safe_message, top_k=2)
            inspection["rag_chunks"] = retrieved_chunks

        # Combine any active tool observation into prompt context
        combined_context = []
        if rag_context:
            combined_context.append(rag_context)
        if tool_observation:
            combined_context.append(tool_observation)
        full_context_str = "\n\n".join(combined_context) if combined_context else None

        # 5. Core LLM Persona & Prompt Construction (Week 1)
        system_prompt = build_system_prompt(
            twin_name=f"{self.name}'s Digital Twin",
            rag_context=full_context_str,
            tools_prompt=self.tool_registry.get_tool_descriptions() if enable_tools else None
        )

        # 6. Context Window Trimming & Token Management (Week 2)
        messages = self.context_manager.trim_history(
            system_prompt=system_prompt,
            history=history or [],
            new_user_message=safe_message
        )
        total_tokens = sum(self.context_manager.estimate_tokens(m["content"]) for m in messages)
        inspection["tokens_estimated"] = total_tokens

        # 7. Core LLM Generation (Week 1)
        raw_response = self.client.generate(messages=messages, temperature=0.7)
        inspection["raw_response"] = raw_response

        # 8. Output Guardrails & PII Scrubbing (Week 3)
        final_response = raw_response
        if enable_guardrails:
            final_response, out_redactions = self.guardrails.redact_pii(raw_response)
            for item in out_redactions:
                if item not in inspection["pii_redacted"]:
                    inspection["pii_redacted"].append(item)

        inspection["final_response"] = final_response
        return inspection
