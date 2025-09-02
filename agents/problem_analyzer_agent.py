from .base_agent import BaseAgent
import re

class ProblemAnalyzerAgent(BaseAgent):
    def __init__(self, name="ProblemAnalyzerAgent"):
        super().__init__(name=name, agent_type="analyzer")

    def analyze(self, problem_text):
        # Try LLM analysis first for better accuracy
        if self.llm_enabled:
            llm_result = self._analyze_with_llm(problem_text)
            if llm_result:
                return llm_result
        
        # Fallback to existing pattern-based analysis
        return self._analyze_with_patterns(problem_text)
    
    def _analyze_with_llm(self, problem_text):
        """Enhanced analysis using LLM"""
        try:
            prompt = f"""
            Analyze this math problem and provide:
            1. Primary mathematical domain (algebra, geometry, combinatorics, number theory, calculus, trigonometry, probability, statistics, linear algebra, analysis)
            2. Complexity level (easy, medium, hard, expert)
            3. Whether external computation is needed (true/false)
            4. Any ambiguities (true/false)
            5. Confidence score (0.0-1.0)
            
            Problem: {problem_text}
            
            Respond in this exact format:
            Domain: [domain]
            Complexity: [complexity]
            Needs External: [true/false]
            Ambiguous: [true/false]
            Confidence: [0.0-1.0]
            """
            
            response = self._call_llm(prompt, "You are an expert mathematical problem analyzer.")
            if not response:
                return None
                
            # Parse the structured response
            domain_match = re.search(r'Domain:\s*(\w+)', response, re.IGNORECASE)
            complexity_match = re.search(r'Complexity:\s*(\w+)', response, re.IGNORECASE)
            external_match = re.search(r'Needs External:\s*(true|false)', response, re.IGNORECASE)
            ambiguous_match = re.search(r'Ambiguous:\s*(true|false)', response, re.IGNORECASE)
            confidence_match = re.search(r'Confidence:\s*([0-9.]+)', response, re.IGNORECASE)
            
            if domain_match and complexity_match:
                return {
                    "domain": domain_match.group(1).lower(),
                    "complexity": complexity_match.group(1).lower(),
                    "needs_external": external_match.group(1).lower() == "true" if external_match else False,
                    "ambiguous": ambiguous_match.group(1).lower() == "true" if ambiguous_match else False,
                    "confidence": float(confidence_match.group(1)) if confidence_match else 0.7,
                    "method": "llm_enhanced"
                }
                
        except Exception as e:
            print(f"LLM analysis failed: {e}")
        
        return None
    
    def _analyze_with_patterns(self, problem_text):
        """Original pattern-based analysis as fallback"""
        domains = {
            "geometry": ["triangle", "circle", "angle", "congruent", "parallel"],
            "algebra": ["equation", "variable", "polynomial", "root", "factor"],
            "combinatorics": [
                "arrangement",
                "combination",
                "permutation",
                "ways",
                "choose",
            ],
            "number theory": ["prime", "divisible", "gcd", "modulo", "integer"],
        }
        text = problem_text.lower()
        domain_scores = {domain: 0 for domain in domains}
        for domain, keywords in domains.items():
            for kw in keywords:
                if kw in text:
                    domain_scores[domain] += 1
        domain = max(domain_scores, key=domain_scores.get)
        complexity = "easy"
        if len(text.split()) > 30 or domain_scores[domain] > 2:
            complexity = "medium"
        if len(text.split()) > 60 or domain_scores[domain] > 4:
            complexity = "hard"
        needs_external = "calculate" in text or "find" in text
        ambiguous = "not sure" in text or "maybe" in text
        return {
            "domain": domain,
            "complexity": complexity,
            "needs_external": needs_external,
            "ambiguous": ambiguous,
            "confidence": 0.6,
            "method": "pattern_based"
        }
