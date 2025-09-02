#!/usr/bin/env python3
"""
Setup script to help create .env file for the Enhanced Math Problem Classifier
"""

import os
import shutil

def setup_environment():
    """Set up the environment configuration file"""
    print("=== Enhanced Math Problem Classifier Environment Setup ===\n")
    
    # Check if .env already exists
    if os.path.exists('.env'):
        print("⚠️  .env file already exists!")
        response = input("Do you want to overwrite it? (y/N): ").strip().lower()
        if response != 'y':
            print("Setup cancelled. Keeping existing .env file.")
            return
        else:
            print("Will overwrite existing .env file.")
    
    # Check if template exists
    if not os.path.exists('env_template.txt'):
        print("❌ env_template.txt not found!")
        print("Please make sure env_template.txt exists in the current directory.")
        return
    
    # Copy template to .env
    try:
        shutil.copy('env_template.txt', '.env')
        print("✓ Created .env file from template")
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return
    
    # Ask for API type preference
    print("\n🔑 API Configuration Setup:")
    print("Choose your API provider:")
    print("1. Azure OpenAI (Recommended for Azure users)")
    print("2. Regular OpenAI")
    
    api_choice = input("Select API provider (1 or 2, default is 1): ").strip()
    
    if api_choice == "2":
        # Regular OpenAI setup
        print("\n🔑 Regular OpenAI API Key Setup:")
        print("To use LLM features, you need an OpenAI API key.")
        print("Get one from: https://platform.openai.com/api-keys")
        
        api_key = input("Enter your OpenAI API key (or press Enter to skip): ").strip()
        
        if api_key:
            # Update .env file with API key
            try:
                with open('.env', 'r') as f:
                    content = f.read()
                
                # Comment out Azure variables and uncomment OpenAI
                content = content.replace('AZURE_OPENAI_API_KEY=your_azure_openai_api_key_here', '# AZURE_OPENAI_API_KEY=your_azure_openai_api_key_here')
                content = content.replace('AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/openai/deployments/your-deployment-name/chat/completions', '# AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/openai/deployments/your-deployment-name/chat/completions')
                content = content.replace('AZURE_OPENAI_DEPLOYMENT=your-deployment-name', '# AZURE_OPENAI_DEPLOYMENT=your-deployment-name')
                content = content.replace('# OPENAI_API_KEY=your_openai_api_key_here', f'OPENAI_API_KEY={api_key}')
                
                with open('.env', 'w') as f:
                    f.write(content)
                
                print("✓ OpenAI API key added to .env file")
                
            except Exception as e:
                print(f"❌ Failed to update .env file: {e}")
                print("Please manually edit .env file and add your API key")
        else:
            print("⚠️  No API key provided. LLM features will be disabled.")
            print("You can add it later by editing the .env file.")
    else:
        # Azure OpenAI setup (default)
        print("\n🔑 Azure OpenAI API Key Setup:")
        print("To use LLM features, you need an Azure OpenAI API key.")
        print("Get one from your Azure OpenAI resource.")
        
        api_key = input("Enter your Azure OpenAI API key (or press Enter to skip): ").strip()
        
        if api_key:
            # Get Azure endpoint
            print("\n🌐 Azure OpenAI Endpoint Setup:")
            print("Enter your Azure OpenAI endpoint URL.")
            print("Example: https://your-resource.openai.azure.com/openai/deployments/your-deployment-name/chat/completions")
            
            endpoint = input("Enter your Azure OpenAI endpoint: ").strip()
            
            if endpoint:
                # Extract deployment name from endpoint
                try:
                    deployment = endpoint.split('/deployments/')[1].split('/')[0]
                except:
                    deployment = input("Enter your deployment name: ").strip()
                
                # Update .env file with Azure credentials
                try:
                    with open('.env', 'r') as f:
                        content = f.read()
                    
                    # Replace placeholders with actual values
                    content = content.replace('your_azure_openai_api_key_here', api_key)
                    content = content.replace('https://your-resource.openai.azure.com/openai/deployments/your-deployment-name/chat/completions', endpoint)
                    content = content.replace('your-deployment-name', deployment)
                    
                    with open('.env', 'w') as f:
                        f.write(content)
                    
                    print("✓ Azure OpenAI credentials added to .env file")
                    print(f"✓ Endpoint: {endpoint}")
                    print(f"✓ Deployment: {deployment}")
                    
                except Exception as e:
                    print(f"❌ Failed to update .env file: {e}")
                    print("Please manually edit .env file and add your Azure credentials")
            else:
                print("⚠️  No endpoint provided. Please edit .env file manually.")
        else:
            print("⚠️  No API key provided. LLM features will be disabled.")
            print("You can add it later by editing the .env file.")
    
    # Ask for other customizations
    print("\n⚙️  Additional Configuration:")
    
    # Model selection
    models = ["gpt-4", "gpt-3.5-turbo", "gpt-4-turbo"]
    print("Available OpenAI models:")
    for i, model in enumerate(models, 1):
        print(f"  {i}. {model}")
    
    model_choice = input(f"Select model (1-{len(models)}, default is 1): ").strip()
    
    if model_choice.isdigit() and 1 <= int(model_choice) <= len(models):
        selected_model = models[int(model_choice) - 1]
        update_env_file('OPENAI_MODEL', selected_model)
        print(f"✓ Model set to: {selected_model}")
    
    # Max tokens
    max_tokens = input("Max tokens for LLM responses (default 1000): ").strip()
    if max_tokens.isdigit():
        update_env_file('OPENAI_MAX_TOKENS', max_tokens)
        print(f"✓ Max tokens set to: {max_tokens}")
    
    # Temperature
    temperature = input("Temperature for LLM responses (default 0.1): ").strip()
    try:
        temp_val = float(temperature)
        if 0.0 <= temp_val <= 2.0:
            update_env_file('OPENAI_TEMPERATURE', str(temp_val))
            print(f"✓ Temperature set to: {temp_val}")
        else:
            print("⚠️  Temperature must be between 0.0 and 2.0, using default")
    except ValueError:
        print("⚠️  Invalid temperature value, using default")
    
    print("\n✅ Environment setup complete!")
    print("\n📝 Next steps:")
    print("1. Review your .env file")
    print("2. Run 'python test_config.py' to verify configuration")
    print("3. Run 'python demo_classifier.py' to test the classifier")
    
    if api_key:
        print("4. LLM features are enabled and ready to use!")
    else:
        print("4. Add your API key to .env to enable LLM features")

def update_env_file(key, value):
    """Update a specific key in the .env file"""
    try:
        with open('.env', 'r') as f:
            lines = f.readlines()
        
        with open('.env', 'w') as f:
            for line in lines:
                if line.startswith(f"{key}="):
                    f.write(f"{key}={value}\n")
                else:
                    f.write(line)
    except Exception as e:
        print(f"⚠️  Failed to update {key}: {e}")

def show_current_env():
    """Show current environment configuration"""
    print("\n=== Current Environment Configuration ===")
    
    if os.path.exists('.env'):
        print("✓ .env file exists")
        try:
            with open('.env', 'r') as f:
                content = f.read()
                print("\nCurrent .env contents:")
                print("-" * 40)
                for line in content.split('\n'):
                    if line.strip() and not line.startswith('#'):
                        if 'OPENAI_API_KEY' in line:
                            # Mask API key for security
                            parts = line.split('=')
                            if len(parts) == 2:
                                key, value = parts
                                if value and value != 'your_openai_api_key_here':
                                    masked_value = f"{value[:8]}...{value[-4:]}" if len(value) > 12 else "***"
                                    print(f"{key}={masked_value}")
                                else:
                                    print(f"{key}=[NOT SET]")
                        else:
                            print(line)
        except Exception as e:
            print(f"❌ Error reading .env file: {e}")
    else:
        print("❌ No .env file found")
        print("Run this script to create one!")

if __name__ == "__main__":
    try:
        setup_environment()
        show_current_env()
    except KeyboardInterrupt:
        print("\n\nSetup cancelled by user.")
    except Exception as e:
        print(f"\n❌ Setup failed: {e}")
        print("Please check the error and try again.")
