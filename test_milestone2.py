#!/usr/bin/env python3
"""
Test Script for Milestone 2: Sophisticated Multi-Agent System
Demonstrates the enhanced agents with LLM integration
"""

import os
from agents.student_agent import StudentAgent
from agents.problem_analyzer_agent import ProblemAnalyzerAgent
from agents.solution_strategist_agent import SolutionStrategistAgent
from agents.verification_learning_agent import VerificationLearningAgent
from agents.solution_explaining_agent import SolutionExplainingAgent
from config import config

def test_enhanced_agents():
    """Test all enhanced agents with LLM integration"""
    
    print("=== Milestone 2: Sophisticated Multi-Agent System Test ===\n")
    
    # Check LLM configuration
    print("🔧 Configuration Check:")
    config.print_config()
    print()
    
    # Initialize agents
    print("🤖 Initializing Enhanced Agents:")
    student = StudentAgent()
    analyzer = ProblemAnalyzerAgent()
    strategist = SolutionStrategistAgent()
    verifier = VerificationLearningAgent()
    explainer = SolutionExplainingAgent()
    
    print(f"✅ Student Agent: {student.name} (LLM: {'Enabled' if student.llm_enabled else 'Disabled'})")
    print(f"✅ Problem Analyzer: {analyzer.name} (LLM: {'Enabled' if analyzer.llm_enabled else 'Disabled'})")
    print(f"✅ Solution Strategist: {strategist.name} (LLM: {'Enabled' if strategist.llm_enabled else 'Disabled'})")
    print(f"✅ Verification Agent: {verifier.name} (LLM: {'Enabled' if verifier.llm_enabled else 'Disabled'})")
    print(f"✅ Solution Explainer: {explainer.name} (LLM: {'Enabled' if explainer.llm_enabled else 'Disabled'})")
    print()
    
    # Test problem
    test_problem = "Find the area of a triangle with base 6 and height 8."
    print(f"📝 Test Problem: {test_problem}")
    print()
    
    # Step 1: Student presents problem
    print("👨‍🎓 Step 1: Student Agent presents problem")
    student_problem = student.present_problem(test_problem)
    print(f"Student Problem: {student_problem['text']}")
    print()
    
    # Step 2: Problem analysis
    print("🔍 Step 2: Problem Analyzer Agent analyzes problem")
    analysis = analyzer.analyze(student_problem["text"])
    print(f"Analysis Result:")
    for key, value in analysis.items():
        print(f"  {key}: {value}")
    print()
    
    # Step 3: Solution strategy
    print("🧠 Step 3: Solution Strategist Agent develops strategies")
    solution = strategist.strategize(student_problem["text"], analysis)
    print(f"Solution Strategies:")
    for i, strategy in enumerate(solution["strategies"], 1):
        print(f"  {i}. {strategy}")
    print(f"Attempted Solution: {solution['attempted_solution']}")
    print()
    
    # Step 4: Solution verification
    print("✅ Step 4: Verification Agent verifies solution")
    verification = verifier.verify(student_problem["text"], solution["attempted_solution"])
    print(f"Verification Result:")
    for key, value in verification.items():
        print(f"  {key}: {value}")
    print()
    
    # Step 5: Solution explanation
    print("📚 Step 5: Solution Explainer Agent explains solution")
    explanation = explainer.explain(student_problem["text"], solution, verification)
    print(f"Explanation:\n{explanation}")
    print()
    
    # Summary
    print("🎯 Summary:")
    print(f"• Problem Domain: {analysis.get('domain', 'Unknown')}")
    print(f"• Complexity: {analysis.get('complexity', 'Unknown')}")
    print(f"• LLM Used: {'Yes' if any([student.llm_enabled, analyzer.llm_enabled, strategist.llm_enabled, verifier.llm_enabled, explainer.llm_enabled]) else 'No'}")
    print(f"• Confidence: {analysis.get('confidence', 'Unknown')}")
    print()
    
    print("🎉 Milestone 2 Test Complete!")

def test_agent_capabilities():
    """Test individual agent capabilities"""
    print("\n=== Testing Individual Agent Capabilities ===\n")
    
    agents = {
        "Student": StudentAgent(),
        "Analyzer": ProblemAnalyzerAgent(),
        "Strategist": SolutionStrategistAgent(),
        "Verifier": VerificationLearningAgent(),
        "Explainer": SolutionExplainingAgent()
    }
    
    for name, agent in agents.items():
        print(f"🔧 {name} Agent Capabilities:")
        if hasattr(agent, 'get_capabilities'):
            capabilities = agent.get_capabilities()
            for key, value in capabilities.items():
                print(f"  {key}: {value}")
        else:
            print(f"  Basic agent with LLM: {'Enabled' if getattr(agent, 'llm_enabled', False) else 'Disabled'}")
        print()

if __name__ == "__main__":
    try:
        test_enhanced_agents()
        test_agent_capabilities()
    except Exception as e:
        print(f"❌ Test failed with error: {e}")
        print("💡 Make sure you have set up your .env file with API keys")
        print("💡 Check that all dependencies are installed")
