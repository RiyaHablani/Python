#!/usr/bin/env python3
"""
Demo Script for Milestone 2: Enhanced Multi-Agent System
Showcases the sophisticated multi-agent system with LLM integration
"""

from orchestrator import SimpleOrchestrator
from config import config

def demo_enhanced_system():
    """Demonstrate the enhanced multi-agent system"""
    
    print("🚀 Milestone 2: Sophisticated Multi-Agent System Demo")
    print("=" * 60)
    
    # Initialize the enhanced orchestrator
    print("\n🔧 Initializing Enhanced Multi-Agent System...")
    orchestrator = SimpleOrchestrator()
    
    # Health check
    print("\n📊 System Health Check:")
    health = orchestrator.health_check()
    for key, value in health.items():
        print(f"  {key}: {value}")
    
    # Test problems
    test_problems = [
        "Find the area of a triangle with base 6 and height 8.",
        "Solve the equation x² + 5x + 6 = 0.",
        "How many ways can you arrange 3 books on a shelf?",
        "Prove that the sum of two odd numbers is even."
    ]
    
    print(f"\n🧮 Testing with {len(test_problems)} different problems...")
    
    for i, problem in enumerate(test_problems, 1):
        print(f"\n{'='*50}")
        print(f"📝 Problem {i}: {problem}")
        print(f"{'='*50}")
        
        try:
            # Full problem solving workflow
            result = orchestrator.solve_problem(problem)
            
            if result.get("success", False):
                print("✅ Problem solved successfully!")
                
                # Display results
                if "classification" in result:
                    print(f"\n🏷️  Classification:")
                    classification = result["classification"]
                    print(f"  Domain: {classification.get('domain', 'Unknown')}")
                    print(f"  Complexity: {classification.get('complexity', 'Unknown')}")
                    print(f"  Confidence: {classification.get('confidence', 'Unknown')}")
                
                if "analysis" in result:
                    print(f"\n🔍 Analysis:")
                    analysis = result["analysis"]
                    print(f"  Method: {analysis.get('method', 'Unknown')}")
                    print(f"  Needs External: {analysis.get('needs_external', 'Unknown')}")
                    print(f"  Ambiguous: {analysis.get('ambiguous', 'Unknown')}")
                
                if "solution" in result:
                    print(f"\n🧠 Solution Strategies:")
                    solution = result["solution"]
                    for j, strategy in enumerate(solution.get("strategies", []), 1):
                        print(f"  {j}. {strategy}")
                
                if "verification" in result:
                    print(f"\n✅ Verification:")
                    verification = result["verification"]
                    print(f"  Verified: {verification.get('verified', 'Unknown')}")
                    print(f"  Method: {verification.get('method', 'Unknown')}")
                    print(f"  Confidence: {verification.get('confidence', 'Unknown')}")
                
                if "explanation" in result:
                    print(f"\n📚 Explanation:")
                    explanation = result["explanation"]
                    print(f"  {explanation[:200]}{'...' if len(explanation) > 200 else ''}")
                
            else:
                print(f"❌ Problem solving failed: {result.get('error', 'Unknown error')}")
                
        except Exception as e:
            print(f"❌ Error processing problem: {e}")
    
    print(f"\n{'='*60}")
    print("🎉 Demo Complete!")
    print("\n💡 Key Features Demonstrated:")
    print("  • LLM-powered problem analysis")
    print("  • Intelligent solution strategy generation")
    print("  • Enhanced verification and learning")
    print("  • Educational solution explanations")
    print("  • Fallback to pattern-based methods when LLM unavailable")
    print("  • Seamless integration between all agents")

def demo_agent_interaction():
    """Demonstrate agent-to-agent interaction"""
    
    print("\n🤝 Agent Interaction Demo")
    print("=" * 40)
    
    orchestrator = SimpleOrchestrator()
    
    # Test a complex problem that requires multiple agents
    complex_problem = """
    In a right triangle ABC with right angle at C, if the hypotenuse AB = 10 
    and one leg AC = 6, find the length of the other leg BC and the area of the triangle.
    """
    
    print(f"📝 Complex Problem: {complex_problem.strip()}")
    
    try:
        result = orchestrator.solve_problem(complex_problem)
        
        if result.get("success", False):
            print("\n✅ Multi-agent collaboration successful!")
            
            # Show the workflow
            print("\n🔄 Agent Workflow:")
            print("  1. Student Agent → Presents problem with context")
            print("  2. Problem Analyzer → Identifies geometry domain, medium complexity")
            print("  3. Solution Strategist → Generates multiple solution approaches")
            print("  4. Verification Agent → Cross-checks using alternative methods")
            print("  5. Solution Explainer → Provides educational step-by-step explanation")
            
            # Show key insights
            if "analysis" in result:
                analysis = result["analysis"]
                print(f"\n🔍 Key Insights:")
                print(f"  • Domain: {analysis.get('domain', 'Unknown')}")
                print(f"  • Complexity: {analysis.get('complexity', 'Unknown')}")
                print(f"  • Confidence: {analysis.get('confidence', 'Unknown')}")
                print(f"  • Method: {analysis.get('method', 'Unknown')}")
            
        else:
            print(f"❌ Complex problem solving failed: {result.get('error', 'Unknown error')}")
            
    except Exception as e:
        print(f"❌ Error in agent interaction demo: {e}")

if __name__ == "__main__":
    try:
        demo_enhanced_system()
        demo_agent_interaction()
    except Exception as e:
        print(f"❌ Demo failed with error: {e}")
        print("💡 Make sure you have set up your .env file with API keys")
        print("💡 Check that all dependencies are installed")
