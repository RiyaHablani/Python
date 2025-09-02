from .base_agent import BaseAgent
import re


class ProblemAnalyzerAgent(BaseAgent):
    def __init__(self, name="ProblemAnalyzerAgent"):
        super().__init__(name=name, agent_type="analyzer")

    def analyze(self, problem_text):
        if self.llm_enabled:
            result = self._analyze_with_llm(problem_text)
            if result:
                return result
        return self._analyze_with_patterns(problem_text)

    def _analyze_with_llm(self, problem_text):
        """Analysis using LLM"""
        try:
            prompt = f"""
            Analyze this math problem and provide:
            Domain: [algebra/geometry/combinatorics/number theory/calculus/trigonometry/probability/statistics/linear algebra/analysis]
            Complexity: [easy/medium/hard/expert]
            Needs External: [true/false]
            Ambiguous: [true/false]
            Confidence: [0.0-1.0]
            
            Problem: {problem_text}
            """
            response = self._call_llm(
                prompt, "You are an expert mathematical problem analyzer."
            )
            if not response:
                return None

            return {
                "domain": re.search(r"Domain:\s*(\w+)", response, re.I)
                .group(1)
                .lower(),
                "complexity": re.search(r"Complexity:\s*(\w+)", response, re.I)
                .group(1)
                .lower(),
                "needs_external": "true" in response.lower(),
                "ambiguous": "ambiguous: true" in response.lower(),
                "confidence": float(
                    re.search(r"Confidence:\s*([0-9.]+)", response, re.I).group(1)
                ),
                "method": "llm_enhanced",
            }
        except Exception:
            return None

    def _analyze_with_patterns(self, problem_text):
        """Fallback analysis"""
        domains = {
            "geometry": ["triangle", "circle", "angle", "parallel"],
            "algebra": ["equation", "variable", "polynomial", "root"],
            "combinatorics": ["arrangement", "combination", "permutation"],
            "number theory": ["prime", "divisible", "gcd", "modulo"],
        }
        text = problem_text.lower()
        domain_scores = {d: sum(kw in text for kw in kws) for d, kws in domains.items()}
        domain = max(domain_scores, key=domain_scores.get)

        word_count = len(text.split())
        if word_count > 60 or domain_scores[domain] > 4:
            complexity = "hard"
        elif word_count > 30 or domain_scores[domain] > 2:
            complexity = "medium"
        else:
            complexity = "easy"

        return {
            "domain": domain,
            "complexity": complexity,
            "needs_external": any(w in text for w in ["calculate", "find"]),
            "ambiguous": any(w in text for w in ["not sure", "maybe"]),
            "confidence": 0.6,
            "method": "pattern_based",
        }
