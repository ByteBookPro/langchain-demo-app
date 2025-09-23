import streamlit as st
import os
from typing import List, Dict, Any, Optional
from datetime import datetime

# LangChain Core imports
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain.memory import ConversationBufferMemory
from langchain_core.chat_history import BaseChatMessageHistory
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
        else:
            response = f"I understand you said: '{last_message}'. I'm a mock AI assistant running in demo mode. For real AI responses, please configure Ollama or Hugging Face models."
        
        return ChatResult(generations=[ChatGeneration(message=AIMessage(content=response))])
    
    @property
    def _llm_type(self) -> str:
        return "mock"

# Page configuration
st.set_page_config(
    page_title="🤖 LangChain Open Source Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for better UI
st.markdown("""
<style>
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
        display: flex;
        align-items: flex-start;
    }
    .chat-message.user {
        background-color: #2b313e;
        flex-direction: row-reverse;
        text-align: right;
    }
    .chat-message.bot {
        background-color: #475063;
    }
    .chat-message .avatar {
        width: 2rem;
        height: 2rem;
        border-radius: 50%;
        margin: 0 0.5rem;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
    }
    .chat-message .message {
        flex: 1;
        padding: 0.5rem;
    }
    .stButton > button {
        width: 100%;
        border-radius: 0.5rem;
    }
    .model-info {
        background-color: #1e1e1e;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferMemory(return_messages=True)
if "current_model" not in st.session_state:
    st.session_state.current_model = "mock"

def get_llm_model(model_name: str, **kwargs):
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
            st.error(f"Failed to load Ollama model: {e}")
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
            st.error(f"Failed to load Ollama Mistral: {e}")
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
            st.error(f"Failed to load Hugging Face model: {e}")
            return MockChatModel()
    
    elif model_name == "huggingface-zephyr" and HUGGINGFACE_AVAILABLE:
        try:
            llm = HuggingFaceEndpoint(
                repo_id="HuggingFaceH4/zephyr-7b-beta",
                task="text-generation",
                max_new_tokens=kwargs.get("max_tokens", 512),
                temperature=kwargs.get("temperature", 0.7),
                do_sample=True,
                repetition_penalty=1.03,
            )
            return ChatHuggingFace(llm=llm, verbose=True)
        except Exception as e:
            st.error(f"Failed to load Hugging Face Zephyr: {e}")
            return MockChatModel()
    
    else:
        return MockChatModel()

def create_chat_chain(model_name: str, system_prompt: str, **kwargs):
    """Create a chat chain with the selected model."""
    
    llm = get_llm_model(model_name, **kwargs)
    
    # Create prompt template with memory
    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "{input}")
    ])
    
    # Create chain
    chain = prompt | llm | StrOutputParser()
    
    return chain

def display_chat_message(role: str, content: str):
    """Display a chat message with proper styling."""
    with st.chat_message(role):
        st.markdown(content)

def main():
    st.title("🤖 LangChain Open Source Chatbot")
    st.markdown("Chat with various open-source LLMs powered by LangChain!")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("⚙️ Configuration")
        
        # Model selection
        available_models = ["mock"]
        model_descriptions = {
            "mock": "Mock Model (Demo Mode)",
            "ollama-llama3.1": "Ollama Llama 3.1 (Local)",
            "ollama-mistral": "Ollama Mistral (Local)", 
            "huggingface-phi3": "Hugging Face Phi-3 Mini",
            "huggingface-zephyr": "Hugging Face Zephyr 7B"
        }
        
        if OLLAMA_AVAILABLE:
            available_models.extend(["ollama-llama3.1", "ollama-mistral"])
        if HUGGINGFACE_AVAILABLE:
            available_models.extend(["huggingface-phi3", "huggingface-zephyr"])
        
        selected_model = st.selectbox(
            "Choose AI Model:",
            available_models,
            format_func=lambda x: model_descriptions.get(x, x)
        )
        
        # Model parameters
        st.subheader("🎛️ Model Parameters")
        temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1)
        max_tokens = st.slider("Max Tokens", 100, 2000, 512, 50)
        
        # System prompt
        st.subheader("🎭 System Prompt")
        system_prompt = st.text_area(
            "System Prompt:",
            value="You are a helpful, knowledgeable, and friendly AI assistant. Provide accurate and helpful responses to user questions.",
            height=100
        )
        
        # Model info
        st.subheader("ℹ️ Model Information")
        if selected_model == "mock":
            st.info("Running in demo mode. Set up Ollama or Hugging Face for real AI responses.")
        elif "ollama" in selected_model:
            st.success("Using Ollama for local inference. Make sure Ollama is running with the required models.")
        elif "huggingface" in selected_model:
            st.success("Using Hugging Face models. Requires internet connection and HF token.")
        
        # Clear chat button
        if st.button("🗑️ Clear Chat History"):
            st.session_state.messages = []
            st.session_state.memory.clear()
            st.rerun()
    
    # Main chat interface
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.subheader("💬 Chat")
        
        # Display chat history
        for message in st.session_state.messages:
            display_chat_message(message["role"], message["content"])
        
        # Chat input
        if prompt := st.chat_input("Type your message here..."):
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": prompt})
            display_chat_message("user", prompt)
            
            # Generate AI response
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    try:
                        # Create chat chain
                        chain = create_chat_chain(
                            selected_model,
                            system_prompt,
                            temperature=temperature,
                            max_tokens=max_tokens
                        )
                        
                        # Prepare chat history for the model
                        chat_history = []
                        for msg in st.session_state.messages[:-1]:  # Exclude the current user message
                            if msg["role"] == "user":
                                chat_history.append(HumanMessage(content=msg["content"]))
                            elif msg["role"] == "assistant":
                                chat_history.append(AIMessage(content=msg["content"]))
                        
                        # Generate response
                        response = chain.invoke({
                            "input": prompt,
                            "chat_history": chat_history
                        })
                        
                        # Display response
                        st.markdown(response)
                        
                        # Add AI response to chat history
                        st.session_state.messages.append({"role": "assistant", "content": response})
                        
                        # Update memory
                        st.session_state.memory.save_context(
                            {"input": prompt},
                            {"output": response}
                        )
                        
                    except Exception as e:
                        error_msg = f"Error generating response: {str(e)}"
                        st.error(error_msg)
                        st.session_state.messages.append({"role": "assistant", "content": error_msg})
    
    with col2:
        st.subheader("📊 Chat Stats")
        st.metric("Total Messages", len(st.session_state.messages))
        st.metric("User Messages", len([m for m in st.session_state.messages if m["role"] == "user"]))
        st.metric("AI Messages", len([m for m in st.session_state.messages if m["role"] == "assistant"]))
        
        # Model status
        st.subheader("🔧 Setup Instructions")
        
        if not OLLAMA_AVAILABLE and not HUGGINGFACE_AVAILABLE:
            st.warning("No open-source LLM packages installed. Install them to use real models:")
            st.code("uv add langchain-ollama langchain-huggingface")
        
        if OLLAMA_AVAILABLE:
            st.success("✅ Ollama integration available")
            st.markdown("""
            **To use Ollama models:**
            1. Install Ollama: https://ollama.com/download
            2. Pull models:
               ```bash
               ollama pull llama3.1
               ollama pull mistral
               ```
            3. Start Ollama service
            """)
        else:
            st.info("💡 Install `langchain-ollama` for local LLM support")
        
        if HUGGINGFACE_AVAILABLE:
            st.success("✅ Hugging Face integration available")
            st.markdown("""
            **To use HF models:**
            1. Get HF token: https://huggingface.co/settings/tokens
            2. Set environment variable:
               ```bash
               export HUGGINGFACEHUB_API_TOKEN="your_token"
               ```
            """)
        else:
            st.info("💡 Install `langchain-huggingface` for HF model support")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666;'>
        <p>🤖 Powered by LangChain | 🚀 Open Source LLMs | 💬 Interactive Chat</p>
        <p>Models: Ollama (Local) • Hugging Face (Cloud) • Mock (Demo)</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
