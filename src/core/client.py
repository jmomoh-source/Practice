"""
Universal LLM Client (Week 1 Curriculum)
Implements the 5 universal building blocks of LLM API communication:
1. Base URL (Endpoint)
2. Authentication Key
3. Request Headers
4. Model Identifier
5. Messages Payload

Supports Fireworks AI, Google Gemini, Groq, and OpenAI out of the box,
with automatic multi-provider failover and a deterministic local fallback
when offline or testing without an API key.
"""
import os
from typing import List, Dict, Any, Optional
import requests


def _load_env_file(env_path: str = ".env") -> None:
    """
    Lightweight .env and Streamlit st.secrets loader that works locally
    and on Streamlit Community Cloud.
    """
    try:
        from dotenv import load_dotenv
        load_dotenv(env_path)
    except ImportError:
        if os.path.exists(env_path):
            try:
                with open(env_path, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#") and "=" in line:
                            k, v = line.split("=", 1)
                            k = k.strip()
                            v = v.strip().strip("'").strip('"')
                            if k and k not in os.environ:
                                os.environ[k] = v
            except Exception:
                pass

    # Also support Streamlit Community Cloud Secrets (st.secrets)
    try:
        import streamlit as st
        for key in ("FIREWORKS_API_KEY", "GEMINI_API_KEY", "GROQ_API_KEY", "OPENAI_API_KEY", "LLM_PROVIDER", "DEFAULT_MODEL", "USER_NAME"):
            if key not in os.environ or not os.environ[key]:
                if key in st.secrets:
                    os.environ[key] = str(st.secrets[key])
    except Exception:
        pass


PROVIDER_CONFIGS: Dict[str, Dict[str, str]] = {
    "fireworks": {
        "name": "Fireworks AI",
        "env_key": "FIREWORKS_API_KEY",
        "base_url": "https://api.fireworks.ai/inference/v1/chat/completions",
        "default_model": "accounts/fireworks/models/llama-v3p3-70b-instruct",
    },
    "groq": {
        "name": "Groq",
        "env_key": "GROQ_API_KEY",
        "base_url": "https://api.groq.com/openai/v1/chat/completions",
        "default_model": "llama-3.3-70b-versatile",
    },
    "gemini": {
        "name": "Google Gemini",
        "env_key": "GEMINI_API_KEY",
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions",
        "default_model": "gemini-2.5-flash",
    },
    "openai": {
        "name": "OpenAI",
        "env_key": "OPENAI_API_KEY",
        "base_url": "https://api.openai.com/v1/chat/completions",
        "default_model": "gpt-4o-mini",
    },
}


def _is_valid_key(key: Optional[str]) -> bool:
    if not key:
        return False
    cleaned = key.strip()
    return bool(cleaned and not cleaned.startswith("your_"))


class UniversalClient:
    """
    Universal REST Client supporting Fireworks AI, Groq, Google Gemini, and OpenAI
    using the 5 universal API components taught in Week 1, with automatic failover
    across configured keys and local offline fallback.
    """
    def __init__(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        provider: Optional[str] = None,
        base_url: Optional[str] = None,
    ):
        _load_env_file()
        self.provider: str = "offline"
        self.provider_name: str = "Local Offline Mode"
        self.api_key: Optional[str] = None
        self.base_url: str = ""
        self.model: str = ""
        self.is_mock: bool = True

        self.configure(api_key=api_key, model=model, provider=provider, base_url=base_url)

    def configure(
        self,
        api_key: Optional[str] = None,
        model: Optional[str] = None,
        provider: Optional[str] = None,
        base_url: Optional[str] = None,
    ) -> None:
        """
        Configures or reconfigures the client provider, API key, endpoint, and model.
        """
        _load_env_file()
        chosen_provider = (provider or os.getenv("LLM_PROVIDER", "")).strip().lower()
        chosen_key = api_key.strip() if api_key else None

        # Detect provider from key prefix if key is provided without provider name
        if _is_valid_key(chosen_key) and chosen_provider not in PROVIDER_CONFIGS:
            assert chosen_key is not None
            if chosen_key.startswith("fw_"):
                chosen_provider = "fireworks"
            elif chosen_key.startswith("AIza"):
                chosen_provider = "gemini"
            elif chosen_key.startswith("gsk_"):
                chosen_provider = "groq"
            elif chosen_key.startswith("sk-"):
                chosen_provider = "openai"
            else:
                chosen_provider = "fireworks"

        # If provider specified, pull its env key if not explicitly passed
        if chosen_provider in PROVIDER_CONFIGS and not _is_valid_key(chosen_key):
            env_val = os.getenv(PROVIDER_CONFIGS[chosen_provider]["env_key"], "")
            if _is_valid_key(env_val):
                chosen_key = env_val.strip()

        # Otherwise scan all supported providers in priority order
        if not _is_valid_key(chosen_key):
            for prov_id in ("fireworks", "groq", "gemini", "openai"):
                env_val = os.getenv(PROVIDER_CONFIGS[prov_id]["env_key"], "")
                if _is_valid_key(env_val):
                    chosen_provider = prov_id
                    chosen_key = env_val.strip()
                    break

        if _is_valid_key(chosen_key) and chosen_provider in PROVIDER_CONFIGS:
            cfg = PROVIDER_CONFIGS[chosen_provider]
            self.provider = chosen_provider
            self.provider_name = cfg["name"]
            self.api_key = chosen_key
            self.base_url = base_url or os.getenv("LLM_BASE_URL") or cfg["base_url"]
            env_model = os.getenv("DEFAULT_MODEL", "").strip()
            self.model = model or env_model or cfg["default_model"]
            self.is_mock = False
        else:
            self.provider = "offline"
            self.provider_name = "Local Offline Mode"
            self.api_key = None
            self.base_url = ""
            self.model = model or os.getenv("DEFAULT_MODEL", "offline-mock")
            self.is_mock = True

    def _get_candidate_endpoints(self) -> List[Dict[str, str]]:
        """
        Returns the primary configured provider first, followed by any other
        configured providers in .env for automatic resilience/failover.
        """
        candidates: List[Dict[str, str]] = []
        if not self.is_mock and self.api_key and self.base_url:
            candidates.append({
                "provider": self.provider,
                "name": self.provider_name,
                "api_key": self.api_key,
                "base_url": self.base_url,
                "model": self.model,
            })

        for prov_id, cfg in PROVIDER_CONFIGS.items():
            if prov_id == self.provider:
                continue
            env_val = os.getenv(cfg["env_key"], "")
            if _is_valid_key(env_val):
                candidates.append({
                    "provider": prov_id,
                    "name": cfg["name"],
                    "api_key": env_val.strip(),
                    "base_url": cfg["base_url"],
                    "model": cfg["default_model"],
                })
        return candidates

    def generate(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.7,
        max_tokens: int = 1024,
        stop: Optional[List[str]] = None,
    ) -> str:
        """
        Executes an inference request using the 5 universal API components,
        with automatic failover across configured providers in .env.
        """
        for candidate in self._get_candidate_endpoints():
            try:
                headers = {
                    "Authorization": f"Bearer {candidate['api_key']}",
                    "Content-Type": "application/json",
                }
                payload: Dict[str, Any] = {
                    "model": candidate["model"],
                    "messages": messages,
                    "temperature": temperature,
                    "max_tokens": max_tokens,
                }
                if stop:
                    payload["stop"] = stop

                response = requests.post(
                    candidate["base_url"],
                    headers=headers,
                    json=payload,
                    timeout=30,
                )
                response.raise_for_status()
                data = response.json()
                # Update active provider indicators to whichever succeeded
                self.provider = candidate["provider"]
                self.provider_name = candidate["name"]
                self.model = candidate["model"]
                return data["choices"][0]["message"]["content"]
            except Exception as err:
                print(
                    f"[UniversalClient] {candidate['name']} request failed ({err}). "
                    f"Trying next configured provider..."
                )

        return self._mock_generate(messages)

    def _mock_generate(self, messages: List[Dict[str, str]]) -> str:
        last_msg = messages[-1]["content"] if messages else ""
        system_msg = next((m["content"] for m in messages if m["role"] == "system"), "")

        if "[Observation from tool '" in system_msg:
            obs_lines = [
                line for line in system_msg.splitlines()
                if line.startswith("[Observation from tool '")
            ]
            obs_summary = " ".join(obs_lines)
            return (
                f"[Digital Twin Offline Mode - Tool Result]: {obs_summary} "
                f"(Ask me anything else or configure FIREWORKS_API_KEY / GEMINI_API_KEY for full neural responses!)"
            )

        if "Context from Jezreal's notes:" in system_msg or "Context from Jezreal's notes:" in last_msg:
            return (
                f"[Digital Twin Offline Mode - Grounded Answer]: "
                f"Based on my personal records, I am Jezreal Momoh, a software engineer and AI participant in the ATF challenge. "
                f"Regarding your query ('{last_msg}'): I have studied LLM architectures, RAG memory pipelines, and agent tools."
            )

        return (
            f"[Digital Twin Offline Mode]: Hi! I am Jezreal Momoh's Digital Twin. "
            f"You asked: '{last_msg}'. Once a live FIREWORKS_API_KEY, GEMINI_API_KEY, or GROQ_API_KEY is configured in .env, "
            f"I run full neural inference."
        )
