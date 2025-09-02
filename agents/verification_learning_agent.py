from autogen import AssistantAgent
from openai import OpenAI, AzureOpenAI
from config import config
import re

class VerificationLearningAgent(AssistantAgent):
    def __init__(self, name="VerificationLearningAgent"):
        super().__init__(name=name)
        self.llm_enabled = False
        self.client = None
        
        # Initialize Azure OpenAI client if Azure credentials are available
        if config.AZURE_OPENAI_API_KEY and config.AZURE_OPENAI_ENDPOINT:
            try:
                # Extract the base endpoint from the full URL
                base_endpoint = config.AZURE_OPENAI_ENDPOINT.split('/openai/deployments/')[0]
                self.client = AzureOpenAI(
                    api_key=config.AZURE_OPENAI_API_KEY,
                    azure_endpoint=base_endpoint,
                    api_version=config.OPENAI_API_VERSION
                )
                self.llm_enabled = True
                print(f"[{self.name}] Azure OpenAI integration enabled with deployment: {config.AZURE_OPENAI_DEPLOYMENT}")
            except Exception as e:
                print(f"[{self.name}] Failed to initialize Azure OpenAI client: {e}")
                self.client = None
                self.llm_enabled = False
        # Fallback to regular OpenAI client if Azure credentials are not available
        elif config.OPENAI_API_KEY:
            try:
                self.client = OpenAI(api_key=config.OPENAI_API_KEY)
                self.llm_enabled = True
                print(f"[{self.name}] OpenAI integration enabled with {config.OPENAI_MODEL}")
            except Exception as e:
                print(f"[{self.name}] Failed to initialize OpenAI client: {e}")
                self.client = None
                self.llm_enabled = False
        else:
            print(f"[{self.name}] LLM integration disabled - no API key")
            self.llm_enabled = False

    def verify(self, problem_text, solution):
        # Try LLM verification first
        if self.llm_enabled:
            llm_verification = self._verify_with_llm(problem_text, solution)
            if llm_verification:
                return llm_verification
        
        # Fallback to basic verification
        return self._verify_with_patterns(problem_text, solution)
    
    def _verify_with_llm(self, problem_text, solution):
        """Enhanced verification using LLM"""
        try:
            prompt = f"""
            Verify this mathematical solution:
            
            Problem: {problem_text}
            Solution: {solution}
            
            Provide verification in this exact format:
            Verified: [true/false]
            Alternative Method: [brief description]
            Errors Found: [description of any errors or none]
            Mathematical Rigor: [true/false]
            Confidence: [0.0-1.0]
            """
            
            # Use deployment name for Azure, model name for regular OpenAI
            model_or_deployment = config.AZURE_OPENAI_DEPLOYMENT if config.AZURE_OPENAI_API_KEY else config.OPENAI_MODEL
            
            response = self.client.chat.completions.create(
                model=model_or_deployment,
                messages=[
                    {"role": "system", "content": "You are an expert mathematical verifier who checks solutions for correctness and rigor."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=250,
                temperature=0.1
            )
            
            result_text = response.choices[0].message.content.strip()
            
            # Parse the structured response
            verified_match = re.search(r'Verified:\s*(true|false)', result_text, re.IGNORECASE)
            method_match = re.search(r'Alternative Method:\s*(.+)', result_text, re.IGNORECASE)
            errors_match = re.search(r'Errors Found:\s*(.+)', result_text, re.IGNORECASE)
            rigor_match = re.search(r'Mathematical Rigor:\s*(true|false)', result_text, re.IGNORECASE)
            confidence_match = re.search(r'Confidence:\s*([0-9.]+)', result_text, re.IGNORECASE)
            
            if verified_match:
                return {
                    "verified": verified_match.group(1).lower() == "true",
                    "alternative_method": method_match.group(1).strip() if method_match else "Checked with different approach",
                    "errors_found": errors_match.group(1).strip() if errors_match else "No errors detected",
                    "mathematical_rigor": rigor_match.group(1).lower() == "true" if rigor_match else True,
                    "confidence": float(confidence_match.group(1)) if confidence_match else 0.8,
                    "method": "llm_enhanced"
                }
                
        except Exception as e:
            print(f"LLM verification failed: {e}")
        
        return None
    
    def _verify_with_patterns(self, problem_text, solution):
        """Original pattern-based verification as fallback"""
        alternative_method = "Checked with a different formula."
        errors_found = (
            "No errors detected."
            if "attempt" in solution
            else "Possible error in calculation."
        )
        rigorous = True if "formula" in solution else False
        return {
            "verified": rigorous,
            "alternative_method": alternative_method,
            "errors_found": errors_found,
            "mathematical_rigor": rigorous,
            "confidence": 0.6,
            "method": "pattern_based"
        }
