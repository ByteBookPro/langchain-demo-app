#!/usr/bin/env python3
"""
Setup script for LangChain Open Source Chatbot
This script helps install and configure Ollama and Hugging Face models.
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def run_command(command: str, description: str) -> bool:
    """Run a command and return success status."""
    print(f"🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {description} completed successfully!")
            return True
        else:
            print(f"❌ {description} failed: {result.stderr}")
            return False
    except Exception as e:
        print(f"❌ {description} failed: {e}")
        return False

def check_command_exists(command: str) -> bool:
    """Check if a command exists in the system."""
    try:
        subprocess.run(f"which {command}", shell=True, capture_output=True, check=True)
        return True
    except subprocess.CalledProcessError:
        return False

def install_ollama():
    """Install Ollama based on the operating system."""
    print("🦙 Installing Ollama...")
    
    system = platform.system().lower()
    
    if system == "darwin":  # macOS
        if check_command_exists("brew"):
            return run_command("brew install ollama", "Installing Ollama via Homebrew")
        else:
            print("📥 Please install Ollama manually from: https://ollama.com/download")
            print("   Or install Homebrew first: /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\"")
            return False
    
    elif system == "linux":
        return run_command("curl -fsSL https://ollama.com/install.sh | sh", "Installing Ollama via install script")
    
    elif system == "windows":
        print("📥 Please install Ollama manually from: https://ollama.com/download")
        return False
    
    else:
        print(f"❌ Unsupported operating system: {system}")
        return False

def setup_ollama_models():
    """Download recommended Ollama models."""
    print("📥 Setting up Ollama models...")
    
    models = [
        "llama3.1",
        "mistral", 
        "codellama",
        "gemma"
    ]
    
    success_count = 0
    for model in models:
        if run_command(f"ollama pull {model}", f"Downloading {model}"):
            success_count += 1
    
    print(f"✅ Successfully downloaded {success_count}/{len(models)} models")
    return success_count > 0

def setup_huggingface():
    """Setup Hugging Face authentication."""
    print("🤗 Setting up Hugging Face...")
    
    print("📋 To use Hugging Face models:")
    print("1. Go to https://huggingface.co/settings/tokens")
    print("2. Create a new token (read access)")
    print("3. Set the environment variable:")
    print("   export HUGGINGFACEHUB_API_TOKEN='your_token_here'")
    print()
    
    # Check if token is already set
    token = os.getenv("HUGGINGFACEHUB_API_TOKEN")
    if token:
        print("✅ HUGGINGFACEHUB_API_TOKEN is already set!")
        return True
    else:
        print("⚠️  HUGGINGFACEHUB_API_TOKEN not found in environment")
        
        # Try to set it interactively
        token = input("Enter your Hugging Face token (or press Enter to skip): ").strip()
        if token:
            # Add to shell profile
            shell_profile = Path.home() / (".bashrc" if os.path.exists(Path.home() / ".bashrc") else ".zshrc")
            with open(shell_profile, "a") as f:
                f.write(f"\nexport HUGGINGFACEHUB_API_TOKEN='{token}'\n")
            print(f"✅ Token added to {shell_profile}")
            print("🔄 Please restart your terminal or run: source ~/.bashrc")
            return True
        else:
            print("⏭️  Skipping Hugging Face setup")
            return False

def test_installations():
    """Test the installations."""
    print("🧪 Testing installations...")
    
    # Test Ollama
    if check_command_exists("ollama"):
        print("✅ Ollama is installed")
        try:
            result = subprocess.run("ollama list", shell=True, capture_output=True, text=True)
            if result.returncode == 0:
                print("✅ Ollama is working")
                print("📋 Available models:")
                print(result.stdout)
            else:
                print("⚠️  Ollama installed but not working properly")
        except Exception as e:
            print(f"⚠️  Error testing Ollama: {e}")
    else:
        print("❌ Ollama not found")
    
    # Test Python packages
    try:
        import langchain_ollama
        print("✅ langchain-ollama package installed")
    except ImportError:
        print("❌ langchain-ollama package not installed")
    
    try:
        import langchain_huggingface
        print("✅ langchain-huggingface package installed")
    except ImportError:
        print("❌ langchain-huggingface package not installed")

def main():
    """Main setup function."""
    print("🚀 LangChain Open Source Chatbot Setup")
    print("=" * 50)
    print("This script will help you set up Ollama and Hugging Face models.")
    print()
    
    # Check current installations
    print("🔍 Checking current installations...")
    test_installations()
    print()
    
    # Setup options
    print("📋 Setup Options:")
    print("1. Install Ollama and download models")
    print("2. Setup Hugging Face authentication")
    print("3. Test all installations")
    print("4. Run chatbot")
    print("5. Exit")
    print()
    
    while True:
        try:
            choice = input("Select option (1-5): ").strip()
            
            if choice == "1":
                if install_ollama():
                    setup_ollama_models()
                print()
            
            elif choice == "2":
                setup_huggingface()
                print()
            
            elif choice == "3":
                test_installations()
                print()
            
            elif choice == "4":
                print("🚀 Starting chatbot...")
                try:
                    subprocess.run([sys.executable, "chatbot_cli.py"])
                except KeyboardInterrupt:
                    print("\n👋 Goodbye!")
                break
            
            elif choice == "5":
                print("👋 Goodbye!")
                break
            
            else:
                print("❌ Invalid choice. Please select 1-5.")
        
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    main()
