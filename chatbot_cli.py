#!/usr/bin/env python3
"""
LangChain Open Source Chatbot - Command Line Interface
Supports multiple open-source LLMs including Ollama and Hugging Face models.
"""

import os
import sys
from typing import List, Dict, Any, Optional
from datetime import datetime

# LangChain Core imports
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain.memory import ConversationBufferMemory
from langchain_core.callbacks import StreamingStdOutCallbackHandler

# Open Source LLM imports
try:
    from langchain_ollama import ChatOllama, OllamaEmbeddings
    OLLAMA_AVAILABLE = True
except ImportError:
    OLLAMA_AVAILABLE = False

try:
    from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint, HuggingFaceEmbeddings
    HUGGINGFACE_AVAILABLE = True
except ImportError:
    HUGGINGFACE_AVAILABLE = False

# Mock LLM for fallback
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import BaseMessage
from langchain_core.outputs import ChatResult, ChatGeneration

class MockChatModel(BaseChatModel):
    """Mock chat model for demonstration when no real LLM is available."""
    
    def _generate(self, messages: List[BaseMessage], **kwargs) -> ChatResult:
        """Generate a mock response."""
        last_message = messages[-1].content if messages else "Hello!"
        
        # Simple mock responses based on keywords
        if "hello" in last_message.lower():
            response = "Hello! I'm a mock AI assistant. To use real LLMs, please set up Ollama or Hugging Face models."
        elif "weather" in last_message.lower():
            response = "I'm a mock assistant, so I can't check real weather. But I can tell you it's always sunny in the world of AI! ☀️"
        elif "help" in last_message.lower():
            response = "I'm here to help! I'm currently running in mock mode. Set up Ollama or Hugging Face for real AI responses."
        elif "langchain" in last_message.lower():
            response = "LangChain is a powerful framework for building LLM applications! It provides tools for chains, agents, memory, and more."
        else:
            response = f"I understand you said: '{last_message}'. I'm a mock AI assistant running in demo mode. For real AI responses, please configure Ollama or Hugging Face models."
        
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=response))])
    
    @property
    def _llm_type(self) -> str:
        return "mock"

class ChatbotCLI:
    """Command-line interface for the LangChain chatbot."""
    
    def __init__(self):
        self.memory = ConversationBufferMemory(return_messages=True)
        self.current_model = "mock"
        self.system_prompt = "You are a helpful, knowledgeable, and friendly AI assistant. Provide accurate and helpful responses to user questions."
        
    def get_available_models(self) -> Dict[str, str]:
        """Get list of available models."""
        models = {
            "mock": "Mock Model (Demo Mode)"
        }
        
        if OLLAMA_AVAILABLE:
            models.update({
                "ollama-llama3.1": "Ollama Llama 3.1 (Local)",
                "ollama-mistral": "Ollama Mistral (Local)",
                "ollama-codellama": "Ollama CodeLlama (Local)",
                "ollama-gemma": "Ollama Gemma (Local)"
            })
        
        if HUGGINGFACE_AVAILABLE:
            models.update({
                "huggingface-phi3": "Hugging Face Phi-3 Mini",
                "huggingface-zephyr": "Hugging Face Zephyr 7B",
                "huggingface-llama2": "Hugging Face Llama 2 7B"
            })
        
        return models
    
    def get_llm_model(self, model_name: str, **kwargs):
        """Get the appropriate LLM model based on selection."""
        
        if model_name == "ollama-llama3.1" and OLLAMA_AVAILABLE:
            try:
                return ChatOllama(
                    model="llama3.1",
                    temperature=kwargs.get("temperature", 0.7),
                    streaming=True,
                    callbacks=[StreamingStdOutCallbackHandler()]
                )
            except Exception as e:
                print(f"❌ Failed to load Ollama Llama 3.1: {e}")
                return MockChatModel()
        
        elif model_name == "ollama-mistral" and OLLAMA_AVAILABLE:
            try:
                return ChatOllama(
                    model="mistral",
                    temperature=kwargs.get("temperature", 0.7),
                    streaming=True,
                    callbacks=[StreamingStdOutCallbackHandler()]
                )
            except Exception as e:
                print(f"❌ Failed to load Ollama Mistral: {e}")
                return MockChatModel()
        
        elif model_name == "ollama-codellama" and OLLAMA_AVAILABLE:
            try:
                return ChatOllama(
                    model="codellama",
                    temperature=kwargs.get("temperature", 0.7),
                    streaming=True,
                    callbacks=[StreamingStdOutCallbackHandler()]
                )
            except Exception as e:
                print(f"❌ Failed to load Ollama CodeLlama: {e}")
                return MockChatModel()
        
        elif model_name == "ollama-gemma" and OLLAMA_AVAILABLE:
            try:
                return ChatOllama(
                    model="gemma",
                    temperature=kwargs.get("temperature", 0.7),
                    streaming=True,
                    callbacks=[StreamingStdOutCallbackHandler()]
                )
            except Exception as e:
                print(f"❌ Failed to load Ollama Gemma: {e}")
                return MockChatModel()
        
        elif model_name == "huggingface-phi3" and HUGGINGFACE_AVAILABLE:
            try:
                llm = HuggingFaceEndpoint(
                    repo_id="microsoft/Phi-3-mini-4k-instruct",
                    task="text-generation",
                    max_new_tokens=kwargs.get("max_tokens", 512),
                    temperature=kwargs.get("temperature", 0.7),
                    do_sample=True,
                    repetition_penalty=1.03,
                )
                return ChatHuggingFace(llm=llm, verbose=True)
            except Exception as e:
                print(f"❌ Failed to load Hugging Face Phi-3: {e}")
                return MockChatModel()
        
        elif model_name == "huggingface-zephyr" and HUGGINGFACE_AVAILABLE:
            try:
                llm = HuggingEndpoint(
                    repo_id="HuggingFaceH4/zephyr-7b-beta",
                    task="text-generation",
                    max_new_tokens=kwargs.get("max_tokens", 512),
                    temperature=kwargs.get("temperature", 0.7),
                    do_sample=True,
                    repetition_penalty=1.03,
                )
                return ChatHuggingFace(llm=llm, verbose=True)
            except Exception as e:
                print(f"❌ Failed to load Hugging Face Zephyr: {e}")
                return MockChatModel()
        
        else:
            return MockChatModel()
    
    def create_chat_chain(self, model_name: str, **kwargs):
        """Create a chat chain with the selected model."""
        
        llm = self.get_llm_model(model_name, **kwargs)
        
        # Create prompt template with memory
        prompt = ChatPromptTemplate.from_messages([
            ("system", self.system_prompt),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}")
        ])
        
        # Create chain
        chain = prompt | llm | StrOutputParser()
        
        return chain
    
    def print_welcome(self):
        """Print welcome message and setup instructions."""
        print("🤖 LangChain Open Source Chatbot")
        print("=" * 50)
        print("Welcome! This chatbot supports multiple open-source LLMs.")
        print()
        
        # Show available models
        models = self.get_available_models()
        print("📋 Available Models:")
        for i, (key, desc) in enumerate(models.items(), 1):
            status = "✅" if key != "mock" else "🔄"
            print(f"  {i}. {status} {desc}")
        print()
        
        # Setup instructions
        if not OLLAMA_AVAILABLE and not HUGGINGFACE_AVAILABLE:
            print("⚠️  No open-source LLM packages installed!")
            print("   Install them to use real models:")
            print("   uv add langchain-ollama langchain-huggingface")
            print()
        
        if OLLAMA_AVAILABLE:
            print("✅ Ollama integration available")
            print("   To use Ollama models:")
            print("   1. Install Ollama: https://ollama.com/download")
            print("   2. Pull models: ollama pull llama3.1")
            print("   3. Start Ollama service")
            print()
        
        if HUGGINGFACE_AVAILABLE:
            print("✅ Hugging Face integration available")
            print("   To use HF models:")
            print("   1. Get HF token: https://huggingface.co/settings/tokens")
            print("   2. Set env var: export HUGGINGFACEHUB_API_TOKEN='your_token'")
            print()
        
        print("Commands:")
        print("  /help     - Show this help message")
        print("  /model    - Change AI model")
        print("  /clear    - Clear chat history")
        print("  /quit     - Exit the chatbot")
        print("=" * 50)
        print()
    
    def select_model(self):
        """Interactive model selection."""
        models = self.get_available_models()
        
        print("🤖 Select AI Model:")
        for i, (key, desc) in enumerate(models.items(), 1):
            status = "✅" if key != "mock" else "🔄"
            print(f"  {i}. {status} {desc}")
        
        while True:
            try:
                choice = input("\nEnter model number (1-{}): ".format(len(models)))
                choice_idx = int(choice) - 1
                
                if 0 <= choice_idx < len(models):
                    model_key = list(models.keys())[choice_idx]
                    self.current_model = model_key
                    print(f"✅ Selected: {models[model_key]}")
                    return
                else:
                    print("❌ Invalid choice. Please try again.")
            except ValueError:
                print("❌ Please enter a valid number.")
    
    def chat_loop(self):
        """Main chat loop."""
        print("💬 Starting chat session...")
        print("Type your message and press Enter. Type '/quit' to exit.")
        print()
        
        while True:
            try:
                # Get user input
                user_input = input("👤 You: ").strip()
                
                # Handle commands
                if user_input.startswith('/'):
                    if user_input == '/quit':
                        print("👋 Goodbye!")
                        break
                    elif user_input == '/help':
                        self.print_welcome()
                        continue
                    elif user_input == '/model':
                        self.select_model()
                        continue
                    elif user_input == '/clear':
                        self.memory.clear()
                        print("🗑️ Chat history cleared!")
                        continue
                    else:
                        print("❌ Unknown command. Type '/help' for available commands.")
                        continue
                
                if not user_input:
                    continue
                
                # Generate AI response
                print("🤖 AI: ", end="", flush=True)
                
                try:
                    # Create chat chain
                    chain = self.create_chat_chain(
                        self.current_model,
                        temperature=0.7,
                        max_tokens=512
                    )
                    
                    # Prepare chat history
                    chat_history = []
                    for msg in self.memory.chat_memory.messages:
                        if isinstance(msg, HumanMessage):
                            chat_history.append(msg)
                        elif isinstance(msg, AIMessage):
                            chat_history.append(msg)
                    
                    # Generate response
                    response = chain.invoke({
                        "input": user_input,
                        "chat_history": chat_history
                    })
                    
                    print()  # New line after response
                    
                    # Update memory
                    self.memory.save_context(
                        {"input": user_input},
                        {"output": response}
                    )
                    
                except Exception as e:
                    print(f"❌ Error: {str(e)}")
                
                print()  # Empty line for readability
                
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except EOFError:
                print("\n👋 Goodbye!")
                break

def main():
    """Main function."""
    chatbot = ChatbotCLI()
    chatbot.print_welcome()
    chatbot.select_model()
    chatbot.chat_loop()

if __name__ == "__main__":
    main()
