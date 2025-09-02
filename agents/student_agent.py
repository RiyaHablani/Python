from .base_agent import BaseAgent
import random

class StudentAgent(BaseAgent):
    def __init__(self, name="StudentAgent"):
        super().__init__(name=name, agent_type="student")
        self.problem_history = []
        self.misconception_patterns = self._load_misconception_patterns()
        self.difficulty_preferences = ["easy", "medium", "hard"]
        
    def _load_misconception_patterns(self) -> dict:
        """Load common student misconceptions by domain"""
        return {
            "geometry": [
                "I think all triangles with equal angles are equilateral.",
                "I'm not sure if I should use the Pythagorean theorem here.",
                "Maybe I can just measure the sides with a ruler?",
                "I think the area formula is base times height for all shapes.",
                "I'm confused about which angle is which."
            ],
            "algebra": [
                "I think I can just move the x to the other side.",
                "I'm not sure if I should factor or use the quadratic formula.",
                "Maybe I can just guess and check?",
                "I think negative numbers don't have square roots.",
                "I'm confused about the order of operations."
            ],
            "combinatorics": [
                "I think I can just multiply all the numbers.",
                "I'm not sure if order matters here.",
                "Maybe I should just list all possibilities?",
                "I think combinations and permutations are the same.",
                "I'm confused about when to add vs multiply."
            ],
            "number_theory": [
                "I think all even numbers are divisible by 4.",
                "I'm not sure if 1 is a prime number.",
                "Maybe I can just check each number one by one?",
                "I think the GCD is always smaller than the LCM.",
                "I'm confused about modular arithmetic."
            ],
            "general": [
                "I'm not sure where to start with this problem.",
                "I think I need more information to solve this.",
                "Maybe I should use a calculator?",
                "I'm confused about what the question is asking.",
                "I think I need to memorize a formula for this."
            ]
        }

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
