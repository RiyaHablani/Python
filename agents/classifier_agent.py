from .base_agent import BaseAgent


class ClassifierAgent(BaseAgent):
    def __init__(self):
        super().__init__("ClassifierAgent")
        self.domains = {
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

    def classify(self, problem):
        text = problem["text"].lower()
        domain_scores = {domain: 0 for domain in self.domains}
        for domain, keywords in self.domains.items():
            for kw in keywords:
                if kw in text:
                    domain_scores[domain] += 1
        domain = max(domain_scores, key=domain_scores.get)
        complexity = "easy"
        if len(text.split()) > 30 or domain_scores[domain] > 2:
            complexity = "medium"
        if len(text.split()) > 60 or domain_scores[domain] > 4:
            complexity = "hard"
        return domain, complexity
