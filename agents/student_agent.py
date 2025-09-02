from .base_agent import BaseAgent
import random

class StudentAgent(BaseAgent):
    def __init__(self, name="StudentAgent"):
        super().__init__(name=name, agent_type="student")
        self.problem_history = []
        self.difficulty_preferences = ["easy", "medium", "hard"]
        
    def present_problem(self, problem_text):
        # Try to generate misconception with LLM first
        if self.llm_enabled:
            misconception = self._generate_llm_misconception(problem_text)
        else:
            # Fallback to basic misconceptions
            misconceptions = [
                "",
                "I think the triangle is equilateral.",
                "I'm not sure if all sides are equal.",
                "Maybe I should use the Pythagorean theorem?",
            ]
            misconception = random.choice(misconceptions)
        
        message = problem_text.copy() if isinstance(problem_text, dict) else {"text": str(problem_text)}
        if misconception:
            message["text"] += " " + misconception
        return message
    
    def _generate_llm_misconception(self, problem_text):
        """Generate student misconception using LLM"""
        try:
            prompt = f"""
            As a student, I'm working on this math problem: "{problem_text}"
            
            Generate a realistic student misconception or confusion about this problem. 
            Make it sound like what a real student might think or say.
            Keep it short (1-2 sentences) and natural.
            """
            
            response = self._call_llm(prompt, "You are a student who needs help understanding a math problem.")
            if response:
                return response.strip()
            
        except Exception as e:
            print(f"LLM misconception generation failed: {e}")
        
        # Fallback to basic misconception
        return "I'm not sure how to approach this problem."
