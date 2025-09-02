#!/usr/bin/env python3
"""
Simple Test Script for Azure OpenAI Integration
Tests that all agents can connect to Azure OpenAI
"""

from agents.student_agent import StudentAgent
from agents.problem_analyzer_agent import ProblemAnalyzerAgent
from agents.solution_strategist_agent import SolutionStrategistAgent
from agents.verification_learning_agent import VerificationLearningAgent
from agents.solution_explaining_agent import SolutionExplainingAgent
from config import config

def test_azure_integration():
    """Test Azure OpenAI integration in all agents"""
    
    print("🚀 Testing Azure OpenAI Integration in All Agents")
    print("=" * 60)
    
    # Check configuration
    print("\n🔧 Configuration Check:")
    print(f"Azure OpenAI API Key: {'✅ Set' if config.AZURE_OPENAI_API_KEY else '❌ Not Set'}")
    print(f"Azure OpenAI Endpoint: {'✅ Set' if config.AZURE_OPENAI_ENDPOINT else '❌ Not Set'}")
    print(f"Azure OpenAI Deployment: {'✅ Set' if config.AZURE_OPENAI_DEPLOYMENT else '❌ Not Set'}")
    print(f"OpenAI API Version: {config.OPENAI_API_VERSION}")
    print()
    
    # Test agents
    agents = {
        "Student": StudentAgent(),
        "Problem Analyzer": ProblemAnalyzerAgent(),
        "Solution Strategist": SolutionStrategistAgent(),
        "Verification": VerificationLearningAgent(),
        "Solution Explainer": SolutionExplainingAgent()
    }
    
    print("🤖 Agent Status:")
    for name, agent in agents.items():
        status = "✅ Enabled" if agent.llm_enabled else "❌ Disabled"
        client_type = "Azure OpenAI" if config.AZURE_OPENAI_API_KEY else "OpenAI" if config.OPENAI_API_KEY else "None"
        print(f"  {name}: {status} ({client_type})")
    
    print()
    
    # Test a simple problem
    test_problem = "Find the area of a triangle with base 6 and height 8."
    print(f"📝 Test Problem: {test_problem}")
    print()
    
    # Test each agent
    for name, agent in agents.items():
        print(f"🧪 Testing {name}...")
        
        try:
            if name == "Student":
                result = agent.present_problem(test_problem)
                print(f"  ✅ Student presented problem with misconception")
                
            elif name == "Problem Analyzer":
                result = agent.analyze(test_problem)
                print(f"  ✅ Analysis: {result.get('domain', 'Unknown')} domain, {result.get('complexity', 'Unknown')} complexity")
                print(f"  ✅ Method: {result.get('method', 'Unknown')}")
                
            elif name == "Solution Strategist":
                analysis = {"domain": "geometry", "complexity": "easy"}
                result = agent.strategize(test_problem, analysis)
                print(f"  ✅ Generated {len(result.get('strategies', []))} strategies")
                
            elif name == "Verification":
                solution = "Area = 1/2 * base * height = 1/2 * 6 * 8 = 24"
                result = agent.verify(test_problem, solution)
                print(f"  ✅ Verification: {result.get('verified', 'Unknown')}")
                print(f"  ✅ Method: {result.get('method', 'Unknown')}")
                
            elif name == "Solution Explainer":
                solution = {"strategies": ["Use area formula"], "attempted_solution": "Area = 24"}
                verification = {"verified": True, "alternative_method": "Checked with formula"}
                result = agent.explain(test_problem, solution, verification)
                print(f"  ✅ Generated explanation ({len(result) if result else 0} characters)")
                
        except Exception as e:
            print(f"  ❌ Error: {e}")
        
        print()
    
    print("🎉 Azure OpenAI Integration Test Complete!")
    print("\n💡 If you see ✅ Enabled for all agents, Azure OpenAI is working!")
    print("💡 If you see ❌ Disabled, check your .env file configuration")

if __name__ == "__main__":
    try:
        test_azure_integration()
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        print("💡 Make sure you have set up your .env file with Azure OpenAI credentials")
