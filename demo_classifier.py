#!/usr/bin/env python3
"""
Interactive demo of the Enhanced Classifier Agent
"""

from agents.enhanced_classifier_agent import EnhancedClassifierAgent

def get_user_input():
    """Get math problem input from user"""
    print("=== Enhanced Math Problem Classifier Demo ===\n")
    
    # Show configuration status
    from config import config
    print("Configuration Status:")
    print(f"  LLM Integration: {'Enabled' if config.AZURE_OPENAI_API_KEY else 'Disabled'}")
    print(f"  OpenAI Model: {config.OPENAI_MODEL}")
    print(f"  Debug Mode: {config.DEBUG_MODE}")
    print(f"  Log Level: {config.LOG_LEVEL}")
    print()
    
    print("Enter your math olympiad problem (or press Enter to use sample problem):")
    user_input = input().strip()
    
    if not user_input:
        # Use sample problem if user doesn't provide input
        user_input = """
        In triangle ABC, points D and E are on sides AB and AC respectively, 
        such that DE is parallel to BC. If AD = 3, DB = 6, and AE = 4, 
        find the length of EC.
        """
        print("\nUsing sample problem:")
        print(user_input.strip())
    else:
        print(f"\nYour problem: {user_input}")
    
    return user_input

def main():
    # Get user input
    problem_text = get_user_input()
    
    print("\n" + "="*60 + "\n")
    
    # Create enhanced classifier
    classifier = EnhancedClassifierAgent()
    
    # Get detailed classification
    print("Analyzing problem...")
    result = classifier.get_detailed_classification(problem_text)
    
    # Display results
    print(f"Domain: {result['domain']}")
    print(f"Complexity: {result['complexity']}")
    print(f"Confidence: {result['confidence']:.2f}")
    print(f"Classification Method: {result['method']}")
    print(f"Reasoning: {result['reasoning']}")
    print(f"Estimated Solving Time: {result['estimated_solving_time']} minutes")
    
    if result['subdomains']:
        print(f"Subdomains: {', '.join(result['subdomains'])}")
    
    if result['key_concepts']:
        print(f"Key Concepts: {', '.join(result['key_concepts'])}")
    
    print(f"\nAvailable Domains: {', '.join(classifier.get_available_domains())}")
    
    # Show configuration tips
    from config import config
    if not config.AZURE_OPENAI_API_KEY:
        print("\n" + "="*60)
        print("💡 To enable LLM features:")
        print("1. Create a .env file using env_template.txt as reference")
        print("2. Add your OpenAI API key: OPENAI_API_KEY=your-key-here")
        print("3. Restart the application")
        print("4. The system will automatically use LLM classification")
    
    # Interactive mode - allow user to classify multiple problems
    while True:
        print("\n" + "="*60)
        print("\nWould you like to classify another problem? (y/n):")
        choice = input().strip().lower()
        
        if choice in ['y', 'yes']:
            print("\nEnter your math olympiad problem:")
            new_problem = input().strip()
            if new_problem:
                print(f"\nAnalyzing: {new_problem}")
                print("-" * 40)
                
                new_result = classifier.get_detailed_classification(new_problem)
                
                print(f"Domain: {new_result['domain']}")
                print(f"Complexity: {new_result['complexity']}")
                print(f"Confidence: {new_result['confidence']:.2f}")
                print(f"Method: {new_result['method']}")
                print(f"Reasoning: {new_result['reasoning']}")
                print(f"Estimated Time: {new_result['estimated_solving_time']} minutes")
            else:
                print("No problem entered. Exiting...")
                break
        else:
            print("Thank you for using the Enhanced Math Problem Classifier!")
            break

if __name__ == "__main__":
    main()
