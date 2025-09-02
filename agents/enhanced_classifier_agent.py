import json
import re
from typing import Dict, Tuple, List, Optional
from openai import OpenAI, AzureOpenAI
from .base_agent import BaseAgent
from config import config


class EnhancedClassifierAgent(BaseAgent):
    def __init__(self):
        super().__init__("EnhancedClassifierAgent")
        self.client = None
        self.domains = {
            "algebra": [
                "equations",
                "polynomials",
                "functions",
                "variables",
                "inequalities",
            ],
            "geometry": [
                "triangles",
                "circles",
                "angles",
                "congruent",
                "parallel",
                "area",
                "volume",
            ],
            "combinatorics": [
                "arrangements",
                "combinations",
                "permutations",
                "ways",
                "choose",
                "count",
            ],
            "number_theory": [
                "primes",
                "divisibility",
                "gcd",
                "lcm",
                "modulo",
                "congruence",
                "integers",
            ],
            "calculus": [
                "derivatives",
                "integrals",
                "limits",
                "continuity",
                "differentiation",
            ],
            "trigonometry": [
                "sine",
                "cosine",
                "tangent",
                "angles",
                "triangles",
                "trigonometric",
            ],
            "probability": ["probability", "chance", "odds", "random", "distribution"],
            "statistics": ["mean", "median", "variance", "standard_deviation", "data"],
            "linear_algebra": [
                "matrices",
                "vectors",
                "eigenvalues",
                "determinants",
                "linear_transformations",
            ],
            "analysis": [
                "sequences",
                "series",
                "convergence",
                "continuity",
                "differentiability",
            ],
        }

        # Initialize Azure OpenAI client if Azure credentials are available
        if config.AZURE_OPENAI_API_KEY and config.AZURE_OPENAI_ENDPOINT:
            try:
                # Extract the base endpoint from the full URL
                base_endpoint = config.AZURE_OPENAI_ENDPOINT.split(
                    "/openai/deployments/"
                )[0]
                self.client = AzureOpenAI(
                    api_key=config.AZURE_OPENAI_API_KEY,
                    azure_endpoint=base_endpoint,
                    api_version=config.OPENAI_API_VERSION,
                )
                print(
                    f"[{self.name}] Azure OpenAI integration enabled with deployment: {config.AZURE_OPENAI_DEPLOYMENT}"
                )
                if config.DEBUG_MODE:
                    print(f"[{self.name}] Debug mode enabled")
            except Exception as e:
                print(f"[{self.name}] Failed to initialize Azure OpenAI client: {e}")
                self.client = None
        # Fallback to regular OpenAI client if Azure credentials are not available
        elif config.OPENAI_API_KEY:
            try:
                self.client = OpenAI(api_key=config.OPENAI_API_KEY)
                print(
                    f"[{self.name}] OpenAI integration enabled with {config.OPENAI_MODEL}"
                )
                if config.DEBUG_MODE:
                    print(f"[{self.name}] Debug mode enabled")
            except Exception as e:
                print(f"[{self.name}] Failed to initialize OpenAI client: {e}")
                self.client = None
        else:
            print(f"[{self.name}] LLM integration disabled - no API key")
            print(
                f"[{self.name}] Set AZURE_OPENAI_API_KEY and AZURE_OPENAI_ENDPOINT in .env file to enable Azure OpenAI features"
            )
            print(
                f"[{self.name}] Or set OPENAI_API_KEY to enable regular OpenAI features"
            )

    def classify_with_llm(self, problem_text: str) -> Dict:
        """Use LLM to classify the problem domain and estimate complexity"""
        if not self.client:
            return self._fallback_classification(problem_text)

        try:
            if config.DEBUG_MODE:
                print(f"[{self.name}] Using LLM classification")
                print(
                    f"[{self.name}] Max tokens: {config.OPENAI_MAX_TOKENS}, Temperature: {config.OPENAI_TEMPERATURE}"
                )

            prompt = self._create_classification_prompt(problem_text)

            if config.DEBUG_MODE:
                print(f"[{self.name}] Sending request to LLM...")

            # Use deployment name for Azure, model name for regular OpenAI
            model_or_deployment = (
                config.AZURE_OPENAI_DEPLOYMENT
                if config.AZURE_OPENAI_API_KEY
                else config.OPENAI_MODEL
            )

            response = self.client.chat.completions.create(
                model=model_or_deployment,
                messages=[
                    {
                        "role": "system",
                        "content": "You are a math olympiad problem classifier. Analyze the given problem and classify it by domain and complexity.",
                    },
                    {"role": "user", "content": prompt},
                ],
                max_tokens=config.OPENAI_MAX_TOKENS,
                temperature=config.OPENAI_TEMPERATURE,
            )

            content = response.choices[0].message.content

            if config.DEBUG_MODE:
                print(f"[{self.name}] Received response from LLM")
                print(f"[{self.name}] Response length: {len(content)} characters")

            return self._parse_llm_response(content, problem_text)

        except Exception as e:
            print(f"[{self.name}] LLM classification failed: {e}")
            if config.DEBUG_MODE:
                print(f"[{self.name}] Falling back to keyword-based classification")
            return self._fallback_classification(problem_text)

    def _create_classification_prompt(self, problem_text: str) -> str:
        """Create a structured prompt for LLM classification"""
        return f"""
Please analyze the following math olympiad problem and provide a classification in JSON format.

Problem:
{problem_text}

Please respond with a JSON object containing:
1. "domain": The primary mathematical domain (choose from: algebra, geometry, combinatorics, number_theory, calculus, trigonometry, probability, statistics, linear_algebra, analysis)
2. "complexity": Difficulty level (easy, medium, hard, expert)
3. "confidence": Confidence score from 0.0 to 1.0
4. "reasoning": Brief explanation of your classification
5. "subdomains": List of relevant subdomains
6. "key_concepts": List of key mathematical concepts involved
7. "estimated_solving_time": Estimated time in minutes for a typical olympiad student

Example response format:
{{
    "domain": "geometry",
    "complexity": "medium",
    "confidence": 0.85,
    "reasoning": "Problem involves triangle properties and angle relationships",
    "subdomains": ["triangle_geometry", "angle_theorems"],
    "key_concepts": ["congruent triangles", "angle bisectors", "isosceles triangles"],
    "estimated_solving_time": 15
}}

Respond only with the JSON object:
"""

    def _parse_llm_response(self, response: str, problem_text: str) -> Dict:
        """Parse the LLM response and extract classification information"""
        try:
            # Extract JSON from response
            json_match = re.search(r"\{.*\}", response, re.DOTALL)
            if json_match:
                result = json.loads(json_match.group())

                # Validate required fields
                required_fields = ["domain", "complexity", "confidence", "reasoning"]
                if all(field in result for field in required_fields):
                    return {
                        "domain": result["domain"],
                        "complexity": result["complexity"],
                        "confidence": result["confidence"],
                        "reasoning": result["reasoning"],
                        "subdomains": result.get("subdomains", []),
                        "key_concepts": result.get("key_concepts", []),
                        "estimated_solving_time": result.get(
                            "estimated_solving_time", 0
                        ),
                        "method": "llm",
                    }

            # If parsing fails, fall back to keyword-based classification
            print(f"[{self.name}] Failed to parse LLM response, using fallback")
            return self._fallback_classification(problem_text)

        except (json.JSONDecodeError, KeyError) as e:
            print(f"[{self.name}] JSON parsing error: {e}")
            return self._fallback_classification(problem_text)

    def _fallback_classification(self, problem_text: str) -> Dict:
        """Fallback to keyword-based classification when LLM is unavailable"""
        text = problem_text.lower()

        # Calculate domain scores
        domain_scores = {domain: 0 for domain in self.domains}
        for domain, keywords in self.domains.items():
            for keyword in keywords:
                if keyword in text:
                    domain_scores[domain] += 1

        # Determine primary domain
        primary_domain = max(domain_scores, key=domain_scores.get)

        # Estimate complexity based on multiple factors
        word_count = len(text.split())
        keyword_density = domain_scores[primary_domain]

        if word_count < 30 and keyword_density <= 2:
            complexity = "easy"
        elif word_count < 60 and keyword_density <= 4:
            complexity = "medium"
        elif word_count < 100 and keyword_density <= 6:
            complexity = "hard"
        else:
            complexity = "expert"

        # Calculate confidence based on keyword density
        max_possible_keywords = len(self.domains[primary_domain])
        confidence = min(keyword_density / max_possible_keywords, 0.9)

        return {
            "domain": primary_domain,
            "complexity": complexity,
            "confidence": confidence,
            "reasoning": f"Keyword-based classification: {keyword_density} keywords found in {primary_domain} domain",
            "subdomains": [],
            "key_concepts": [],
            "estimated_solving_time": self._estimate_solving_time(
                complexity, word_count
            ),
            "method": "keyword_based",
        }

    def _estimate_solving_time(self, complexity: str, word_count: int) -> int:
        """Estimate solving time based on complexity and problem length"""
        base_times = {"easy": 5, "medium": 15, "hard": 30, "expert": 60}

        base_time = base_times.get(complexity, 15)

        # Adjust for problem length
        if word_count > 100:
            base_time += 15
        elif word_count > 50:
            base_time += 10
        elif word_count > 20:
            base_time += 5

        return base_time

    def classify(self, problem: Dict) -> Tuple[str, str]:
        """Main classification method - returns domain and complexity for backward compatibility"""
        if isinstance(problem, dict) and "text" in problem:
            problem_text = problem["text"]
        else:
            problem_text = str(problem)

        result = self.classify_with_llm(problem_text)
        return result["domain"], result["complexity"]

    def get_detailed_classification(self, problem: Dict) -> Dict:
        """Get detailed classification information"""
        if isinstance(problem, dict) and "text" in problem:
            problem_text = problem["text"]
        else:
            problem_text = str(problem)

        return self.classify_with_llm(problem_text)

    def get_available_domains(self) -> List[str]:
        """Get list of available domains for classification"""
        return list(self.domains.keys())

    def add_domain_keywords(self, domain: str, keywords: List[str]):
        """Add new keywords for a domain"""
        if domain in self.domains:
            self.domains[domain].extend(keywords)
        else:
            self.domains[domain] = keywords
