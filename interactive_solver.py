#!/usr/bin/env python3
"""
Interactive Math Problem Solver
Allows users to input math problems and see all 5 agents work together
"""

from agents.student_agent import StudentAgent
from agents.problem_analyzer_agent import ProblemAnalyzerAgent
from agents.solution_strategist_agent import SolutionStrategistAgent
from agents.verification_learning_agent import VerificationLearningAgent
from agents.solution_explaining_agent import SolutionExplainingAgent
from config import config
import time

def print_header():
    """Print a nice header for the interactive solver"""
    print("=" * 80)
    print("🧮 INTERACTIVE MATH PROBLEM SOLVER - MILESTONE 2")
    print("=" * 80)
    print("🤖 Powered by 5 Specialized AI Agents:")
    print("   👨‍🎓 Student Agent - Presents problems with misconceptions")
    print("   🔍 Problem Analyzer - Detects domain and complexity")
    print("   🧠 Solution Strategist - Generates solution strategies")
    print("   ✅ Verification Agent - Cross-checks solutions")
    print("   📚 Solution Explainer - Provides step-by-step explanations")
    print("=" * 80)

def get_user_problem():
    """Get math problem from user"""
    print("\n📝 Enter your math problem:")
    print("💡 Examples:")
    print("   • Find the area of a triangle with base 6 and height 8")
    print("   • Solve the equation x² + 5x + 6 = 0")
    print("   • How many ways can you arrange 3 books on a shelf?")
    print("   • Prove that the sum of two odd numbers is even")
    print("\n🔤 Type your problem (or 'quit' to exit):")
    
    while True:
        problem = input("> ").strip()
        if problem.lower() in ['quit', 'exit', 'q']:
            return None
        if problem:
            return problem
        print("❌ Please enter a valid problem.")

def solve_problem_interactive(problem_text):
    """Solve a problem using all 5 agents with interactive output"""
    
    print(f"\n🚀 SOLVING: {problem_text}")
    print("=" * 60)
    
    # Initialize all agents
    print("\n🤖 Initializing AI Agents...")
    student = StudentAgent()
    analyzer = ProblemAnalyzerAgent()
    strategist = SolutionStrategistAgent()
    verifier = VerificationLearningAgent()
    explainer = SolutionExplainingAgent()
    
    # Step 1: Student presents problem
    print("\n👨‍🎓 STEP 1: Student Agent presents problem")
    print("   Generating student context and misconceptions...")
    student_problem = student.present_problem(problem_text)
    print(f"   ✅ Student Problem: {student_problem['text']}")
    
    # Step 2: Problem analysis
    print("\n🔍 STEP 2: Problem Analyzer Agent analyzes problem")
    print("   Analyzing mathematical domain and complexity...")
    analysis = analyzer.analyze(student_problem["text"])
    print(f"   ✅ Domain: {analysis.get('domain', 'Unknown')}")
    print(f"   ✅ Complexity: {analysis.get('complexity', 'Unknown')}")
    print(f"   ✅ Method: {analysis.get('method', 'Unknown')}")
    print(f"   ✅ Confidence: {analysis.get('confidence', 'Unknown')}")
    
    # Step 3: Solution strategy
    print("\n🧠 STEP 3: Solution Strategist Agent develops strategies")
    print("   Generating multiple solution approaches...")
    solution = strategist.strategize(student_problem["text"], analysis)
    print(f"   ✅ Generated {len(solution.get('strategies', []))} strategies:")
    for i, strategy in enumerate(solution.get("strategies", []), 1):
        print(f"      {i}. {strategy}")
    
    # Step 4: Solution verification
    print("\n✅ STEP 4: Verification Agent verifies solution")
    print("   Cross-checking with alternative methods...")
    verification = verifier.verify(student_problem["text"], solution["attempted_solution"])
    print(f"   ✅ Verified: {verification.get('verified', 'Unknown')}")
    print(f"   ✅ Method: {verification.get('method', 'Unknown')}")
    print(f"   ✅ Alternative Method: {verification.get('alternative_method', 'Unknown')}")
    print(f"   ✅ Errors Found: {verification.get('errors_found', 'Unknown')}")
    
    # Step 5: Solution explanation
    print("\n📚 STEP 5: Solution Explainer Agent explains solution")
    print("   Generating educational step-by-step explanation...")
    explanation = explainer.explain(student_problem["text"], solution, verification)
    print(f"   ✅ Explanation Generated ({len(explanation) if explanation else 0} characters)")
    
    # Display final results
    print("\n" + "=" * 60)
    print("🎯 FINAL SOLUTION SUMMARY")
    print("=" * 60)
    
    print(f"📝 Problem: {problem_text}")
    print(f"🏷️  Domain: {analysis.get('domain', 'Unknown')}")
    print(f"📊 Complexity: {analysis.get('complexity', 'Unknown')}")
    print(f"🎯 Confidence: {analysis.get('confidence', 'Unknown')}")
    print(f"🔧 Method Used: {analysis.get('method', 'Unknown')}")
    
    print(f"\n🧠 Solution Strategies:")
    for i, strategy in enumerate(solution.get("strategies", []), 1):
        print(f"   {i}. {strategy}")
    
    print(f"\n✅ Verification: {verification.get('verified', 'Unknown')}")
    print(f"🔍 Alternative Method: {verification.get('alternative_method', 'Unknown')}")
    
    print(f"\n📚 Step-by-Step Explanation:")
    if explanation:
        print(f"   {explanation}")
    else:
        print("   No explanation generated.")
    
    print("\n" + "=" * 60)
    
    return {
        "analysis": analysis,
        "solution": solution,
        "verification": verification,
        "explanation": explanation
    }

def main():
    """Main interactive loop"""
    print_header()
    
    # Check configuration
    print("\n🔧 System Configuration:")
    if config.AZURE_OPENAI_API_KEY:
        print("   ✅ Azure OpenAI: Enabled")
        print(f"   📍 Endpoint: {config.AZURE_OPENAI_ENDPOINT}")
        print(f"   🚀 Deployment: {config.AZURE_OPENAI_DEPLOYMENT}")
    elif config.OPENAI_API_KEY:
        print("   ✅ OpenAI: Enabled")
        print(f"   🤖 Model: {config.OPENAI_MODEL}")
    else:
        print("   ❌ LLM: Disabled (no API key)")
        print("   💡 Set up your .env file to enable AI features")
    
    print("\n🚀 Ready to solve math problems!")
    
    while True:
        # Get problem from user
        problem = get_user_problem()
        if problem is None:
            break
        
        try:
            # Solve the problem
            start_time = time.time()
            result = solve_problem_interactive(problem)
            end_time = time.time()
            
            print(f"\n⏱️  Total solving time: {end_time - start_time:.2f} seconds")
            
            # Ask if user wants to solve another problem
            print("\n🔄 Solve another problem? (y/n):")
            continue_solving = input("> ").lower().strip()
            if continue_solving not in ['y', 'yes', 'continue']:
                break
                
        except Exception as e:
            print(f"\n❌ Error solving problem: {e}")
            print("💡 Please try a different problem or check your configuration")
            continue
    
    print("\n👋 Thanks for using the Interactive Math Problem Solver!")
    print("🎉 Milestone 2: Sophisticated Multi-Agent System completed successfully!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye! Thanks for using the solver!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        print("💡 Please check your configuration and try again")
