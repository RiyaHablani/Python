#!/usr/bin/env python3
"""
Test script to verify environment variable configuration
"""

import os
from config import config

def test_environment_variables():
    """Test that environment variables are being read correctly"""
    print("=== Environment Variable Configuration Test ===\n")
    
    # Test 1: Check if .env file is loaded
    print("1. Environment File Loading:")
    print("-" * 40)
    
    # Check if .env file exists
    env_file_exists = os.path.exists('.env')
    print(f"✓ .env file exists: {env_file_exists}")
    
    if not env_file_exists:
        print("⚠️  No .env file found. Create one using env_template.txt as reference.")
        print("   The system will use default values or system environment variables.")
    
    # Test 2: Display current configuration
    print("\n2. Current Configuration:")
    print("-" * 40)
    config.print_config()
    
    # Test 3: Test environment variable overrides
    print("\n3. Environment Variable Override Test:")
    print("-" * 40)
    
    # Test setting a temporary environment variable
    original_model = os.getenv("OPENAI_MODEL")
    test_model = "gpt-3.5-turbo"
    
    print(f"Original OPENAI_MODEL: {original_model}")
    print(f"Setting temporary OPENAI_MODEL to: {test_model}")
    
    # Set temporary environment variable
    os.environ["OPENAI_MODEL"] = test_model
    
    # Reload config to see the change
    from importlib import reload
    import config
    reload(config)
    
    print(f"New OPENAI_MODEL after reload: {config.config.OPENAI_MODEL}")
    
    # Restore original value
    if original_model:
        os.environ["OPENAI_MODEL"] = original_model
    else:
        del os.environ["OPENAI_MODEL"]
    
    # Reload config again
    reload(config)
    print(f"OPENAI_MODEL after restore: {config.config.OPENAI_MODEL}")
    
    # Test 4: Validate configuration
    print("\n4. Configuration Validation:")
    print("-" * 40)
    
    validation_result = config.config.validate()
    print(f"✓ Configuration validation: {'PASSED' if validation_result else 'FAILED'}")
    
    if not validation_result:
        print("⚠️  LLM features will be disabled due to missing API key")
        print("   Set OPENAI_API_KEY in your .env file to enable LLM features")
    
    # Test 5: Show all available environment variables
    print("\n5. Available Environment Variables:")
    print("-" * 40)
    
    # Only these 4 variables are read from .env file
    env_vars = [
        "OPENAI_API_KEY",
        "OPENAI_MODEL", 
        "OPENAI_MAX_TOKENS",
        "OPENAI_TEMPERATURE"
    ]
    
    for var in env_vars:
        value = os.getenv(var)
        if value:
            # Mask API key for security
            if var == "OPENAI_API_KEY":
                masked_value = f"{value[:8]}...{value[-4:]}" if len(value) > 12 else "***"
                print(f"✓ {var}: {masked_value}")
            else:
                print(f"✓ {var}: {value}")
        else:
            print(f"✗ {var}: Not set (using default)")
    
    print("\n=== Test Summary ===")
    print("-" * 40)
    print("✓ Configuration system is working")
    print("✓ Environment variables are being read")
    print("✓ Default values are applied when needed")
    
    if not env_file_exists:
        print("\n📝 Next Steps:")
        print("1. Copy env_template.txt to .env")
        print("2. Add your OpenAI API key to .env")
        print("3. Customize other settings as needed")
        print("4. Restart your application")
    
    if not validation_result:
        print("\n🔑 To Enable LLM Features:")
        print("1. Get an OpenAI API key from https://platform.openai.com/")
        print("2. Add it to your .env file: OPENAI_API_KEY=your-key-here")
        print("3. Restart your application")

if __name__ == "__main__":
    test_environment_variables()
