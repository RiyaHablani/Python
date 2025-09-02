import os
from typing import Optional
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    # Azure OpenAI API Configuration
    AZURE_OPENAI_API_KEY: Optional[str] = os.getenv("AZURE_OPENAI_API_KEY")
    AZURE_OPENAI_ENDPOINT: Optional[str] = os.getenv("AZURE_OPENAI_ENDPOINT")
    AZURE_OPENAI_DEPLOYMENT: Optional[str] = os.getenv("AZURE_OPENAI_DEPLOYMENT")
    OPENAI_API_VERSION: str = os.getenv("OPENAI_API_VERSION", "2024-02-15-preview")
    
    # OpenAI API Configuration (fallback for regular OpenAI)
    OPENAI_API_KEY: Optional[str] = os.getenv("OPENAI_API_KEY")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4")
    OPENAI_MAX_TOKENS: int = int(os.getenv("OPENAI_MAX_TOKENS", "1000"))
    OPENAI_TEMPERATURE: float = float(os.getenv("OPENAI_TEMPERATURE", "0.1"))
    
    # Other configurations use hardcoded defaults
    MAX_VERIFICATION_AGENTS: int = 3
    DOMAIN_CONFIDENCE_THRESHOLD: float = 0.7
    COMPLEXITY_CONFIDENCE_THRESHOLD: float = 0.6
    MCP_SERVER_TIMEOUT: int = 30
    LOG_LEVEL: str = "INFO"
    DEBUG_MODE: bool = False
    CACHE_ENABLED: bool = True
    
    @classmethod
    def validate(cls) -> bool:
        """Validate that required configuration is present"""
        if not cls.AZURE_OPENAI_API_KEY and not cls.OPENAI_API_KEY:
            print("Warning: No API key set. LLM features will be disabled.")
            return False
        return True
    
    @classmethod
    def print_config(cls):
        """Print current configuration (without sensitive data)"""
        print("=== Current Configuration ===")
        print(f"Azure OpenAI Endpoint: {cls.AZURE_OPENAI_ENDPOINT}")
        print(f"Azure OpenAI Deployment: {cls.AZURE_OPENAI_DEPLOYMENT}")
        print(f"OpenAI API Version: {cls.OPENAI_API_VERSION}")
        print(f"OpenAI Model: {cls.OPENAI_MODEL}")
        print(f"OpenAI Max Tokens: {cls.OPENAI_MAX_TOKENS}")
        print(f"OpenAI Temperature: {cls.OPENAI_TEMPERATURE}")
        print(f"Max Verification Agents: {cls.MAX_VERIFICATION_AGENTS}")
        print(f"Domain Confidence Threshold: {cls.DOMAIN_CONFIDENCE_THRESHOLD}")
        print(f"Complexity Confidence Threshold: {cls.COMPLEXITY_CONFIDENCE_THRESHOLD}")
        print(f"MCP Server Timeout: {cls.MCP_SERVER_TIMEOUT}")
        print(f"Log Level: {cls.LOG_LEVEL}")
        print(f"Debug Mode: {cls.DEBUG_MODE}")
        print(f"Cache Enabled: {cls.CACHE_ENABLED}")
        
        if cls.AZURE_OPENAI_API_KEY:
            print(f"Azure OpenAI Integration: Enabled")
            print(f"Azure API Key Length: {len(cls.AZURE_OPENAI_API_KEY)} characters")
        elif cls.OPENAI_API_KEY:
            print(f"OpenAI Integration: Enabled")
            print(f"OpenAI API Key Length: {len(cls.OPENAI_API_KEY)} characters")
        else:
            print(f"LLM Integration: Disabled")

config = Config()
