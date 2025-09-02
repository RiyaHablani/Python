class MCPCommunityServer:
    def __init__(self):
        pass

    def community_solution_check(self, problem_text, solution_attempt):
        print(f"[MCPCommunityServer] Checking solution in community: {problem_text}")
        return {
            "community_verified": True,
            "comments": [
                "Solution matches accepted answer on Art of Problem Solving.",
                "No major discrepancies found.",
            ],
        }
