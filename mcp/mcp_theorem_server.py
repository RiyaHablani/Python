class MCPTheoremServer:
    def __init__(self):
        pass

    def find_theorem(self, keywords):
        print(f"[MCPTheoremServer] Looking up theorems for: {keywords}")
        return {
            "theorems": ["Isosceles Triangle Theorem", "Side-Angle-Side Congruence"],
            "sources": ["MathWorld", "Wolfram Alpha"],
        }
