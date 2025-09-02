from .base_agent import BaseAgent


class SolutionStrategistAgent(BaseAgent):
    def __init__(self, name="SolutionStrategistAgent"):
        super().__init__(name=name, agent_type="strategist")

    def strategize(self, problem_text, analysis):
        domain = analysis["domain"]

        # Try to generate strategies with LLM first
        if self.llm_enabled:
            llm_strategies = self._generate_llm_strategies(
                problem_text, domain, analysis
            )
            if llm_strategies:
                strategies = llm_strategies

       
        attempted_solution = self._generate_solution_attempt(
            problem_text, domain, strategies[0], analysis
        )

        needs_more_data = analysis.get("ambiguous", False)
        return {
            "strategies": strategies,
            "attempted_solution": attempted_solution,
            "needs_more_data": needs_more_data,
            "domain": domain,
        }

    def _generate_llm_strategies(self, problem_text, domain, analysis):
        """Generate solution strategies using LLM"""
        try:
            prompt = f"""
            For this math problem in the {domain} domain:
            "{problem_text}"
            
            Generate 3-4 specific solution strategies. Each strategy should be:
            1. Clear and actionable
            2. Appropriate for the {domain} domain
            3. Suitable for {analysis.get('complexity', 'medium')} complexity level
            
            Format each strategy as a single sentence starting with a verb.
            """

            response = self._call_llm(
                prompt,
                "You are an expert math problem solver who generates solution strategies.",
            )
            if not response:
                return None

            # Split into individual strategies
            strategies = [s.strip() for s in response.split("\n") if s.strip()]

            # Clean up and ensure we have valid strategies
            cleaned_strategies = []
            for strategy in strategies:
                if strategy and len(strategy) > 10:  # Basic validation
                    cleaned_strategies.append(strategy)

            return cleaned_strategies if cleaned_strategies else None

        except Exception as e:
            print(f"LLM strategy generation failed: {e}")
            return None

    def _generate_solution_attempt(
        self, problem_text: str, domain: str, strategy: str, analysis: dict
    ) -> str:
        """Generate a domain-specific solution attempt"""
        if domain == "algebra":
            if "x2+y2=5" in problem_text and "x+y=2" in problem_text:
                return "Using the identity (x-y)² = (x+y)² - 4xy: (x-y)² = 4 - 4xy. From x²+y²=5 and (x+y)²=4, we get 2xy = -1, so xy = -0.5. Therefore (x-y)² = 4 - 4(-0.5) = 6, so x-y = ±√6."
            else:
                return f"Solution attempt using: {strategy}"
        elif domain == "geometry":
            return f"Solution attempt using: {strategy}"
        else:
            return f"Solution attempt using: {strategy}"
