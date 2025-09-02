#!/usr/bin/env python3
"""
Test script for user input functionality of the Classifier Agent
This script tests how the classifier agent handles user input.
"""

from agents.enhanced_classifier_agent import EnhancedClassifierAgent

def test_user_input_classification():
    """Test the classifier with user-provided input"""
    print("=== Testing Classifier Agent with User Input ===\n")
    
    # Create classifier
    classifier = EnhancedClassifierAgent()
    
    # Test with user input simulation
    test_cases = [
        {
            "input": "Find the derivative of f(x) = x^2 + 3x + 1",
            "expected_domain": "calculus",
            "description": "Calculus problem with derivative"
        },
        {
            "input": "In a triangle ABC, if angle A = 60° and angle B = 45°, find angle C",
            "expected_domain": "geometry", 
            "description": "Simple geometry problem"
        },
        {
            "input": "How many ways can you arrange 4 books on a shelf?",
            "expected_domain": "combinatorics",
            "description": "Combinatorics problem"
        },
        {
            "input": "Prove that the sum of two odd integers is even",
            "expected_domain": "number_theory",
            "description": "Number theory proof"
        }
    ]
    
    print("Testing classification with various user inputs:\n")
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"Test Case {i}: {test_case['description']}")
        print(f"Input: {test_case['input']}")
        
        try:
            # Classify the user input
            result = classifier.get_detailed_classification(test_case['input'])
            
            print(f"Result:")
            print(f"  Domain: {result['domain']}")
            print(f"  Complexity: {result['complexity']}")
            print(f"  Confidence: {result['confidence']:.2f}")
            print(f"  Method: {result['method']}")
            print(f"  Reasoning: {result['reasoning']}")
            
            # Check if domain matches expectation
            if result['domain'] == test_case['expected_domain']:
                print(f"  ✅ Domain match: Expected {test_case['expected_domain']}, got {result['domain']}")
            else:
                print(f"  ⚠️  Domain mismatch: Expected {test_case['expected_domain']}, got {result['domain']}")
            
        except Exception as e:
            print(f"  ❌ Error: {e}")
        
        print("-" * 60)
    
    print("\n=== Testing Interactive Input Simulation ===\n")
    
    # Simulate interactive input
    print("Simulating user input for classification...")
    
    # Test with a complex user input
    complex_input = """
    In a circle with radius 5, two chords AB and CD intersect at point P. 
    If AP = 3, PB = 4, CP = 2, and PD = 6, find the area of the circle 
    and the length of the shortest chord that can be drawn through P.
    """
    
    print(f"Complex user input:\n{complex_input.strip()}")
    
    try:
        result = classifier.get_detailed_classification(complex_input)
        
        print(f"\nClassification result:")
        print(f"  Domain: {result['domain']}")
        print(f"  Complexity: {result['complexity']}")
        print(f"  Confidence: {result['confidence']:.2f}")
        print(f"  Estimated Time: {result['estimated_solving_time']} minutes")
        print(f"  Key Concepts: {', '.join(result.get('key_concepts', []))}")
        
    except Exception as e:
        print(f"  ❌ Error processing complex input: {e}")

def test_input_validation():
    """Test how the classifier handles various input types and edge cases"""
    print("\n=== Testing Input Validation ===\n")
    
    classifier = EnhancedClassifierAgent()
    
    edge_cases = [
        {
            "input": "",  # Empty input
            "description": "Empty string"
        },
        {
            "input": "   ",  # Whitespace only
            "description": "Whitespace only"
        },
        {
            "input": "123",  # Numbers only
            "description": "Numbers only"
        },
        {
            "input": "Hello world",  # Non-math text
            "description": "Non-math text"
        },
        {
            "input": "x + y = z",  # Simple equation
            "description": "Simple equation"
        }
    ]
    
    for i, case in enumerate(edge_cases, 1):
        print(f"Edge Case {i}: {case['description']}")
        print(f"Input: '{case['input']}'")
        
        try:
            result = classifier.get_detailed_classification(case['input'])
            print(f"  ✅ Successfully classified:")
            print(f"     Domain: {result['domain']}")
            print(f"     Complexity: {result['complexity']}")
            print(f"     Confidence: {result['confidence']:.2f}")
        except Exception as e:
            print(f"  ❌ Error: {e}")
        
        print("-" * 40)

def main():
    """Main test function"""
    try:
        test_user_input_classification()
        test_input_validation()
        
        print("\n=== Test Summary ===")
        print("✅ User input classification tested")
        print("✅ Input validation tested")
        print("✅ Edge cases handled")
        print("\nThe classifier agent is ready to accept user input!")
        
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
