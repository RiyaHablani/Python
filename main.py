from agents.student_agent import StudentAgent
from agents.problem_analyzer_agent import ProblemAnalyzerAgent
from agents.solution_strategist_agent import SolutionStrategistAgent
from agents.verification_learning_agent import VerificationLearningAgent
from agents.solution_explaining_agent import SolutionExplainingAgent
from agents.enhanced_classifier_agent import EnhancedClassifierAgent
from utils.problem_parser import parse_problem
from knowledge_base import KnowledgeBase
from orchestrator import SimpleOrchestrator

from mcp.mcp_math_server import MCPMathServer
from mcp.mcp_theorem_server import MCPTheoremServer
from mcp.mcp_computation_server import MCPComputationServer
from mcp.mcp_community_server import MCPCommunityServer

from config import config

def consensus_vote(agents, solution_attempt):
    votes = []
    for agent in agents:
        result = agent.verify("dummy_text", solution_attempt)
        votes.append(result["verified"])
    return votes.count(True) > votes.count(False)


def main():
    print("=== Math Olympiad Problem Solver (Enhanced) ===")
    print("Enter your Math Olympiad problem:")
    problem_text = input()

    # Use enhanced orchestrator for better classification
    try:
        orchestrator = SimpleOrchestrator()
        health_status = orchestrator.health_check()
        print(f"\n[System] Health Status: {health_status['orchestrator']}")
        
        # Solve problem using enhanced orchestrator
        result = orchestrator.solve_problem(problem_text)
        
        if "error" in result:
            print(f"\n[Error] {result['error']}")
            print("Falling back to original workflow...")
            # Fallback to original workflow
            run_original_workflow(problem_text)
            return
        
        # Display enhanced results
        print(f"\n[Enhanced Classification] Domain: {result['classification']['domain']}, Complexity: {result['classification']['complexity']}")
        print(f"[Confidence] {result['classification']['details']['confidence']:.2f}")
        print(f"[Reasoning] {result['classification']['details']['reasoning']}")
        print(f"[Verification] {result['verification']}")
        print(f"\n[Explanation] {result['explanation']}")
        
        # Continue with MCP integrations using enhanced results
        run_mcp_integrations(problem_text, result)
        
    except Exception as e:
        print(f"\n[Error] Enhanced workflow failed: {e}")
        print("Falling back to original workflow...")
        run_original_workflow(problem_text)


def run_original_workflow(problem_text):
    """Original workflow as fallback"""
    parsed_problem = parse_problem(problem_text)
    student = StudentAgent()
    student_problem = student.present_problem(parsed_problem)
    print(f"\n[StudentAgent] Problem presented: {student_problem}")

    classifier = EnhancedClassifierAgent()
    classification = classifier.get_detailed_classification(student_problem)
    domain, complexity = classification["domain"], classification["complexity"]
    print(f"[EnhancedClassifierAgent] Domain: {domain}, Complexity: {complexity}")
    print(f"[EnhancedClassifierAgent] Confidence: {classification['confidence']:.2f}")
    print(f"[EnhancedClassifierAgent] Method: {classification['method']}")
    print(f"[EnhancedClassifierAgent] Reasoning: {classification['reasoning']}")

    analyzer = ProblemAnalyzerAgent()
    analysis = analyzer.analyze(student_problem["text"])
    print(f"[ProblemAnalyzerAgent] Analysis: {analysis}")

    strategist = SolutionStrategistAgent()
    solution = strategist.strategize(student_problem["text"], analysis)
    print(f"[SolutionStrategistAgent] Solution: {solution}")

    knowledge_base = KnowledgeBase()
    knowledge_base.contribute(
        "SolutionStrategistAgent", "pattern", solution["strategies"]
    )
    knowledge_base.contribute(
        "ProblemAnalyzerAgent", "theorem", "Isosceles triangle properties"
    )

    verification_agents = [
        VerificationLearningAgent(name=f"Verifier_{i}") for i in range(config.MAX_VERIFICATION_AGENTS)
    ]
    verifier = VerificationLearningAgent()
    verification = verifier.verify(
        student_problem["text"], solution["attempted_solution"]
    )
    print(f"[VerificationLearningAgent] Verification: {verification}")

    print("\n[MCP Server Integrations:] ")
    run_mcp_integrations(student_problem["text"], {"solution": solution})

    if complexity == "hard" or analysis["ambiguous"]:
        print(
            "[Orchestration] Multiple agents verifying due to complexity/ambiguity..."
        )
        consensus = consensus_vote(verification_agents, solution["attempted_solution"])
        print(f"[Consensus] Solution verified by majority: {consensus}")
        if not consensus:
            print(
                "[Conflict Resolution] Agents disagree. Requesting further analysis or alternate strategies."
            )
            alternate_solution = strategist.strategize(
                student_problem["text"], analysis
            )
            print(f"[SolutionStrategistAgent] Alternate Solution: {alternate_solution}")
            knowledge_base.contribute(
                "SolutionStrategistAgent", "pattern", alternate_solution["strategies"]
            )

    explainer = SolutionExplainingAgent()
    explanation = explainer.explain(student_problem["text"], solution, verification)
    print(f"\n[SolutionExplainingAgent] Explanation:\n{explanation}")

    print("\n[KnowledgeBase] Solution Patterns:")
    for agent, pattern in knowledge_base.get_patterns():
        print(f"  {agent}: {pattern}")
    print("[KnowledgeBase] Useful Theorems:")
    for agent, theorem in knowledge_base.get_theorems():
        print(f"  {agent}: {theorem}")


def run_mcp_integrations(problem_text, result):
    """Run MCP server integrations"""
    print("\n[MCP Server Integrations:] ")

    mcp_math = MCPMathServer()
    math_lookup = mcp_math.serp_math_lookup(problem_text)
    print(f"[MCPMathServer] Math Lookup: {math_lookup}")

    mcp_theorem = MCPTheoremServer()
    theorem_results = mcp_theorem.find_theorem(["isosceles", "triangle", "congruent"])
    print(f"[MCPTheoremServer] Theorem Results: {theorem_results}")

    mcp_computation = MCPComputationServer()
    computation_result = mcp_computation.compute_math(
        "Area of triangle with sides AB=AC, BD=DC"
    )
    print(f"[MCPComputationServer] Computation Result: {computation_result}")

    mcp_community = MCPCommunityServer()
    community_check = mcp_community.community_solution_check(
        problem_text, result['solution']['attempted_solution']
    )
    print(f"[MCPCommunityServer] Community Check: {community_check}")


if __name__ == "__main__":
    main()
