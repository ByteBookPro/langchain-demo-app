#!/usr/bin/env python3
"""
Quick demo script for the LangChain Open Source Chatbot
This script demonstrates the chatbot capabilities without requiring user interaction.
"""

import sys
import os
from datetime import datetime

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def demo_mock_chatbot():
    """Demonstrate the mock chatbot functionality."""
    print("🤖 LangChain Open Source Chatbot Demo")
    print("=" * 50)
    print(f"Demo started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Import the mock model
    try:
        from chatbot_cli import MockChatModel
        print("✅ Successfully imported MockChatModel")
        
        # Create mock model instance
        mock_llm = MockChatModel()
        print("✅ Created MockChatModel instance")
        
        # Test different types of queries
        test_queries = [
            "Hello! How are you?",
            "What's the weather like today?",
            "Can you help me with Python programming?",
            "Tell me about LangChain",
            "What is machine learning?"
        ]
        
        print("\n💬 Testing Mock Chatbot Responses:")
        print("-" * 40)
        
        for i, query in enumerate(test_queries, 1):
            print(f"\n{i}. Query: {query}")
            
            # Create message
            from langchain_core.messages import HumanMessage
            message = HumanMessage(content=query)
            
            # Get response
            try:
                response = mock_llm._generate([message])
                ai_message = response.generations[0].message
                print(f"   Response: {ai_message.content}")
            except Exception as e:
                print(f"   Error: {e}")
        
        print("\n✅ Mock chatbot demo completed successfully!")
        
    except ImportError as e:
        print(f"❌ Import error: {e}")
        return False
    except Exception as e:
        print(f"❌ Demo error: {e}")
        return False
    
    return True

def demo_available_models():
    """Show available models and their status."""
    print("\n📋 Available Models Status:")
    print("-" * 40)
    
    # Check Ollama
    try:
        from langchain_ollama import ChatOllama
        print("✅ Ollama integration: Available")
        print("   Models: Llama 3.1, Mistral, CodeLlama, Gemma")
        print("   Setup: Install Ollama and pull models")
    except ImportError:
        print("❌ Ollama integration: Not installed")
        print("   Install: uv add langchain-ollama")
    
    # Check Hugging Face
    try:
        from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
        print("✅ Hugging Face integration: Available")
        print("   Models: Phi-3, Zephyr, Llama 2, and thousands more")
        print("   Setup: Get HF token and set HUGGINGFACEHUB_API_TOKEN")
    except ImportError:
        print("❌ Hugging Face integration: Not installed")
        print("   Install: uv add langchain-huggingface")
    
    # Check Mock
    try:
        from chatbot_cli import MockChatModel
        print("✅ Mock model: Always available")
        print("   Purpose: Demo and testing")
    except ImportError:
        print("❌ Mock model: Error importing")

def demo_setup_instructions():
    """Show setup instructions."""
    print("\n🚀 Quick Setup Instructions:")
    print("-" * 40)
    
    print("1. 🦙 Ollama (Local Models):")
    print("   • Install: brew install ollama (macOS)")
    print("   • Download models: ollama pull llama3.1")
    print("   • Start service: ollama serve")
    print()
    
    print("2. 🤗 Hugging Face (Cloud Models):")
    print("   • Get token: https://huggingface.co/settings/tokens")
    print("   • Set env var: export HUGGINGFACEHUB_API_TOKEN='your_token'")
    print()
    
    print("3. 🌐 Run Chatbot:")
    print("   • Web UI: streamlit run chatbot_app.py")
    print("   • CLI: python chatbot_cli.py")
    print("   • Setup: python setup_chatbot.py")

def main():
    """Main demo function."""
    print("🎯 LangChain Open Source Chatbot - Quick Demo")
    print("=" * 60)
    
    # Run demos
    success = demo_mock_chatbot()
    demo_available_models()
    demo_setup_instructions()
    
    print("\n" + "=" * 60)
    if success:
        print("🎉 Demo completed successfully!")
        print("\nNext steps:")
        print("1. Set up Ollama or Hugging Face for real AI responses")
        print("2. Run: streamlit run chatbot_app.py")
        print("3. Or run: python chatbot_cli.py")
        print("4. Check CHATBOT_README.md for detailed instructions")
    else:
        print("❌ Demo encountered errors. Check the output above.")
    
    print("\n📚 Resources:")
    print("• Repository: https://github.com/ByteBookPro/langchain-demo-app")
    print("• Documentation: CHATBOT_README.md")
    print("• LangChain: https://python.langchain.com/")
    print("• Ollama: https://ollama.com/")
    print("• Hugging Face: https://huggingface.co/")

if __name__ == "__main__":
    main()
