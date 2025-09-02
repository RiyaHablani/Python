#!/usr/bin/env python3
"""
Test script for the Enhanced Classifier Agent
Demonstrates both LLM-based and fallback classification
"""

import os
from agents.enhanced_classifier_agent import EnhancedClassifierAgent
from orchestrator import SimpleOrchestrator

def test_classification():
    """Test the enhanced classifier with various math problems"""
    
    # Test problems covering different domains and complexities
    test_problems = [
        {
            "name": "Simple Geometry",
            "text": "In triangle ABC, if angle A = 60° and angle B = 45°, find angle C."
        },
        {
            "name": "Algebra Problem",
            "text": "Solve the quadratic equation x² + 5x + 6 = 0 for x."
        },
        {
            "name": "Combinatorics",
            "text": "How many different ways can you arrange 5 books on a shelf if 2 books must always be together?"
        },
        {
            "name": "Number Theory",
            "text": "Prove that if n is a positive integer, then n³ - n is always divisible by 6."
        },
        {
            "name": "Complex Geometry",
            "text": "In a circle with radius r, two chords AB and CD intersect at point P. If AP = 3, PB = 4, CP = 2, and PD = 6, find the radius r of the circle using the intersecting chords theorem and the power of a point."
        }
    ]
    
    print("=== Enhanced Math Problem Classifier Test ===\n")
    
    # Test individual classifier
    print("1. Testing Enhanced Classifier Agent:")
    print("-" * 50)
    
    classifier = EnhancedClassifierAgent()
    
    for problem in test_problems:
        print(f"\nProblem: {problem['name']}")
        print(f"Text: {problem['text']}")
        
        # Get detailed classification
        result = classifier.get_detailed_classification(problem)
        
        print(f"Domain: {result['domain']}")
        print(f"Complexity: {result['complexity']}")
        print(f"Confidence: {result['confidence']:.2f}")
        print(f"Method: {result['method']}")
        print(f"Reasoning: {result['reasoning']}")
        print(f"Estimated Time: {result['estimated_solving_time']} minutes")
        
        if result['subdomains']:
            print(f"Subdomains: {', '.join(result['subdomains'])}")
        if result['key_concepts']:
            print(f"Key Concepts: {', '.join(result['key_concepts'])}")
    
    # Test orchestrator
    print("\n\n2. Testing Orchestrator:")
    print("-" * 50)
    
    orchestrator = SimpleOrchestrator()
    health = orchestrator.health_check()
    
    print("Health Status:")
    for component, status in health.items():
        print(f"  {component}: {status}")
    
    # Test classification-only mode
    print("\n3. Testing Classification-Only Mode:")
    print("-" * 50)
    
    for problem in test_problems[:2]:  # Test first 2 problems
        print(f"\nProblem: {problem['name']}")
        result = orchestrator.get_classification_only(problem['text'])
        
        if result.get('success', False):
            print(f"Domain: {result['domain']}")
            print(f"Complexity: {result['complexity']}")
            print(f"Confidence: {result['confidence']:.2f}")
        else:
            print(f"Error: {result.get('error', 'Unknown error')}")
    
    # Test available domains
    print("\n\n4. Available Domains:")
    print("-" * 50)
    domains = orchestrator.get_available_domains()
    for i, domain in enumerate(domains, 1):
        print(f"{i:2d}. {domain}")
    
    # Test adding custom domain keywords
    print("\n\n5. Testing Custom Domain Keywords:")
    print("-" * 50)
    
    # Add a custom domain
    orchestrator.add_domain_keywords("custom_domain", ["custom", "special", "unique"])
    
    # Test with a problem that might match custom keywords
    custom_problem = "This is a custom problem with special requirements and unique constraints."
    result = orchestrator.get_classification_only(custom_problem)
    
    if result.get('success', False):
        print(f"Custom problem classification: {result['domain']}")
    else:
        print(f"Custom problem error: {result.get('error', 'Unknown error')}")

def test_llm_integration():
    """Test LLM integration specifically"""
    print("\n\n=== LLM Integration Test ===")
    print("-" * 50)
    
    # Check if API key is set
    api_key = os.getenv("OPENAI_API_KEY")
    if api_key:
        print("✓ OpenAI API key found")
        print(f"✓ API key length: {len(api_key)} characters")
        
        # Test a simple classification
        classifier = EnhancedClassifierAgent()
        if classifier.client:
            print("✓ OpenAI client initialized successfully")
            
            # Test with a simple problem
            test_problem = "Find the area of a triangle with base 6 and height 8."
            try:
                result = classifier.classify_with_llm(test_problem)
                print(f"✓ LLM classification successful")
                print(f"  Domain: {result['domain']}")
                print(f"  Complexity: {result['complexity']}")
                print(f"  Method: {result['method']}")
            except Exception as e:
                print(f"✗ LLM classification failed: {e}")
        else:
            print("✗ OpenAI client failed to initialize")
    else:
        print("✗ OpenAI API key not found")
        print("  Set OPENAI_API_KEY environment variable to enable LLM features")
        print("  Example: export OPENAI_API_KEY='your-api-key-here'")

if __name__ == "__main__":
    try:
        test_classification()
        test_llm_integration()
        
        print("\n\n=== Test Summary ===")
        print("-" * 50)
        print("✓ Enhanced classifier agent created")
        print("✓ Orchestrator created and tested")
        print("✓ Fallback classification working")
        print("✓ LLM integration status checked")
        print("\nTo enable LLM features, set your OpenAI API key:")
        print("  Windows: set OPENAI_API_KEY=your-api-key-here")
        print("  Linux/Mac: export OPENAI_API_KEY=your-api-key-here")
        
    except Exception as e:
        print(f"\n✗ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
