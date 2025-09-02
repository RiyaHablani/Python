from openai import AzureOpenAI
from typing import Dict, Any, Optional
from config import config
import json
import logging


class BaseAgent:
    def __init__(self, name: str, agent_type: str = "base"):
        self.name = name
        self.agent_type = agent_type
        self.logger = logging.getLogger(f"Agent.{name}")

        # LLM configuration
        self.model = config.OPENAI_MODEL
        self.max_tokens = config.OPENAI_MAX_TOKENS
        self.temperature = config.OPENAI_TEMPERATURE

        # Initialize Azure OpenAI client if Azure credentials are available
        self.client, self.llm_enabled = None, False
        if config.AZURE_OPENAI_API_KEY and config.AZURE_OPENAI_ENDPOINT:
            try:
                base_endpoint = config.AZURE_OPENAI_ENDPOINT.split(
                    "/openai/deployments/"
                )[0]
                self.client = AzureOpenAI(
                    api_key=config.AZURE_OPENAI_API_KEY,
                    azure_endpoint=base_endpoint,
                    api_version=config.OPENAI_API_VERSION,
                )
                self.llm_enabled = True
                print(
                    f"[{self.name}] Azure OpenAI integration enabled with deployment: {config.AZURE_OPENAI_DEPLOYMENT}"
                )
            except Exception as e:
                print(f"[{self.name}] Failed to initialize Azure OpenAI client: {e}")
        else:
            print(f"[{self.name}] LLM integration disabled - no API key")

    def communicate(
        self, message: str, context: Optional[Dict[str, Any]] = None
    ) -> str:
        """Base communication method - must be overridden by subclasses"""
        raise NotImplementedError("Agents must implement communicate method.")

    def _call_llm(self, prompt: str, system_message: str = None) -> Optional[str]:
        """Make a call to the LLM API using Azure OpenAI"""
        if not self.llm_enabled or not self.client:
            self.logger.warning(
                f"{self.name}: LLM not available, falling back to basic logic"
            )
            return None

        try:
            messages = []
            if system_message:
                messages.append({"role": "system", "content": system_message})
            messages.append({"role": "user", "content": prompt})

            response = self.client.chat.completions.create(
                model=config.AZURE_OPENAI_DEPLOYMENT,
                messages=messages,
                max_tokens=self.max_tokens,
                temperature=self.temperature,
            )
            return response.choices[0].message.content
        except Exception as e:
            self.logger.error(f"{self.name}: LLM call failed: {e}")
            return None

    def _parse_llm_response(self, response: str, expected_format: str = "text") -> Any:
        """Parse LLM response based on expected format"""
        if expected_format == "json":
            try:
                return json.loads(response)
            except json.JSONDecodeError:
                self.logger.error(f"{self.name}: Failed to parse JSON response")
                return None
        return response

    def get_capabilities(self) -> Dict[str, Any]:
        """Return agent capabilities"""
        return {
            "name": self.name,
            "type": self.agent_type,
            "llm_enabled": self.llm_enabled,
            "capabilities": [],
        }
