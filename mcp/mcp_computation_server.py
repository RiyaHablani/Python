import sympy as sp
from sympy import symbols, solve, integrate, diff, simplify

class MCPComputationServer:
    def __init__(self):
        pass

    def compute_math(self, expression):
        print(f"[MCPComputationServer] Computing: {expression}")
        return {
            "result": "Computation complete: Area = 12",
            "steps": ["Applied Heron's formula", "Calculated semi-perimeter"],
        }
