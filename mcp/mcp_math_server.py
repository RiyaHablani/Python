class MCPMathServer:
    def __init__(self):
        pass

    def serp_math_lookup(self, problem_text):
        print(f"[MCPMathServer] Searching for similar problems: {problem_text}")
        return {
            "similar_problems": [
                "Triangle congruence proofs from Math StackExchange",
                "Isosceles triangle properties from Wolfram Alpha",
            ],
            "discussions": ["Discussion on congruent triangles in geometry forums"],
        }
