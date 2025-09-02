from .base_agent import BaseAgent


class SolutionExplainingAgent(BaseAgent):
    def __init__(self, name="SolutionExplainingAgent"):
        super().__init__(name=name, agent_type="explainer")

    def explain(self, problem_text, solution, verification):
        # Try to generate explanation with LLM first
        if self.llm_enabled:
            llm_explanation = self._explain_with_llm(problem_text, solution, verification)
            if llm_explanation:
                return llm_explanation
        
        # Fallback to existing explanation logic
        return self._explain_with_patterns(problem_text, solution, verification)
    
    def _explain_with_llm(self, problem_text, solution, verification):
        """Generate enhanced explanation using LLM"""
        try:
            prompt = f"""
            Explain this math problem solution step by step for a student:
            
            Problem: {problem_text}
            Solution: {solution}
            Verification: {verification}
            
            Provide a clear, educational explanation that:
            1. Breaks down the solution into logical steps
            2. Highlights key mathematical concepts
            3. Explains the reasoning behind each step
            4. Addresses any student misconceptions
            5. Is suitable for learning and understanding
            
            Keep it clear and educational, not just a list of steps.
            """
            
            response = self._call_llm(prompt, "You are an expert math teacher who explains solutions clearly and educationally.")
            if response:
                explanation = response.strip()
                
                # Basic validation
                if len(explanation) > 50:  # Ensure we got a meaningful response
                    return explanation
            
        except Exception as e:
            print(f"LLM explanation generation failed: {e}")
        
        return None
    
    def _explain_with_patterns(self, problem_text, solution, verification):
        """Original pattern-based explanation as fallback"""
        explanation = (
            f"Let's solve the problem step by step:\n"
            f"1. {solution['strategies'][0]}\n"
            f"2. {solution['attempted_solution']}\n"
            f"3. Verification: {verification['alternative_method']}\n"
            f"4. {verification['errors_found']}\n"
            f"Conclusion: The solution is {'correct' if verification['verified'] else 'not fully verified'}."
        )
        return explanation
