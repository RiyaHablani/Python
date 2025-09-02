from .base_agent import BaseAgent


class ClassifierAgent(BaseAgent):
    def __init__(self):
        super().__init__("ClassifierAgent")
        self.domains = {
            "geometry": ["triangle", "circle", "angle", "parallel"],
            "algebra": ["equation", "variable", "polynomial", "root"],
            "combinatorics": ["arrangement", "combination", "permutation"],
            "number theory": ["prime", "divisible", "gcd", "modulo"],
        }

    def classify(self, problem):
        text = problem["text"].lower()
        domain_scores = {domain: 0 for domain in self.domains}

        for domain, keywords in self.domains.items():
            for kw in keywords:
                if kw in text:
                    domain_scores[domain] += 1

        domain = max(domain_scores, key=domain_scores.get)

        # Simple rule-based complexity
        word_count = len(text.split())
        if word_count > 60 or domain_scores[domain] > 4:
            complexity = "hard"
        elif word_count > 30 or domain_scores[domain] > 2:
            complexity = "medium"
        else:
            complexity = "easy"

        return domain, complexity
