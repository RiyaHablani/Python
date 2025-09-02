#!/usr/bin/env python3
"""
Standalone Classifier Agent with User Input
This script allows users to input math problems and get them classified by the Enhanced Classifier Agent.
"""

from agents.enhanced_classifier_agent import EnhancedClassifierAgent
from config import config

def display_welcome():
    """Display welcome message and configuration status"""
    print("=" * 70)
    print("🔢 Enhanced Math Problem Classifier Agent")
    print("=" * 70)
    print()
    
    # Show configuration status
    print("📋 Configuration Status:")
    print(f"  • LLM Integration: {'✅ Enabled' if config.OPENAI_API_KEY else '❌ Disabled'}")
    if config.OPENAI_API_KEY:
        print(f"  • OpenAI Model: {config.OPENAI_MODEL}")
    print(f"  • Debug Mode: {'✅ On' if config.DEBUG_MODE else '❌ Off'}")
    print(f"  • Log Level: {config.LOG_LEVEL}")
    print()

def get_problem_input():
    """Get math problem input from user"""
    print("📝 Enter your math olympiad problem:")
    print("   (You can enter multiple lines - press Enter twice when done)")
    print("   (Or type 'sample' to use a sample problem)")
    print()
    
    lines = []
    while True:
        line = input()
        if line.strip() == "":
            if lines:  # Empty line after content means done
                break
        elif line.strip().lower() == "sample":
            return get_sample_problem()
        else:
            lines.append(line)
    
    if not lines:
        print("No problem entered. Using sample problem...")
        return get_sample_problem()
    
    return "\n".join(lines)

def get_sample_problem():
    """Return a sample math problem"""
    return """In triangle ABC, points D and E are on sides AB and AC respectively, 
such that DE is parallel to BC. If AD = 3, DB = 6, and AE = 4, 
find the length of EC."""

def display_classification_result(result):
    """Display the classification result in a formatted way"""
    print("\n" + "=" * 70)
    print("🎯 CLASSIFICATION RESULTS")
    print("=" * 70)
    
    # Main classification
    print(f"📊 Domain: {result['domain'].upper()}")
    print(f"⚡ Complexity: {result['complexity'].upper()}")
    print(f"🎯 Confidence: {result['confidence']:.1%}")
    print(f"⏱️  Estimated Time: {result['estimated_solving_time']} minutes")
    print(f"🔍 Method: {result['method'].replace('_', ' ').title()}")
    
    print(f"\n💭 Reasoning: {result['reasoning']}")
    
    # Additional details if available
    if result.get('subdomains'):
        print(f"\n📚 Subdomains: {', '.join(result['subdomains'])}")
    
    if result.get('key_concepts'):
        print(f"\n🔑 Key Concepts: {', '.join(result['key_concepts'])}")

def display_available_domains(classifier):
    """Display available domains for classification"""
    print(f"\n🌐 Available Domains: {', '.join(classifier.get_available_domains())}")

def main():
    """Main function to run the interactive classifier"""
    display_welcome()
    
    # Create enhanced classifier
    classifier = EnhancedClassifierAgent()
    
    # Show available domains
    display_available_domains(classifier)
    
    # Main interaction loop
    while True:
        print("\n" + "-" * 70)
        
        # Get problem from user
        problem_text = get_problem_input()
        
        print(f"\n📖 Problem to analyze:")
        print(f"   {problem_text}")
        
        # Classify the problem
        print("\n🔍 Analyzing problem...")
        try:
            result = classifier.get_detailed_classification(problem_text)
            display_classification_result(result)
        except Exception as e:
            print(f"\n❌ Error during classification: {e}")
            print("Please try again with a different problem.")
            continue
        
        # Ask if user wants to continue
        print("\n" + "-" * 70)
        print("\n🔄 Would you like to classify another problem?")
        print("   Options: y/yes (continue), n/no (exit), q/quit (exit)")
        
        choice = input("   Your choice: ").strip().lower()
        
        if choice in ['n', 'no', 'q', 'quit']:
            break
        elif choice not in ['y', 'yes']:
            print("   Invalid choice. Exiting...")
            break
    
    print("\n" + "=" * 70)
    print("👋 Thank you for using the Enhanced Math Problem Classifier!")
    print("   Good luck with your math olympiad problems!")
    print("=" * 70)

if __name__ == "__main__":
    main()
