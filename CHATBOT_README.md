# 🤖 LangChain Open Source Chatbot

A comprehensive chatbot application built with LangChain that supports multiple open-source Large Language Models (LLMs). This project demonstrates how to integrate various LLM providers including Ollama (local models) and Hugging Face (cloud models) into a single, unified chat interface.

## 🌟 Features

### 🤖 **Multiple LLM Support**
- **Ollama Models** (Local Inference):
  - Llama 3.1 (7B, 8B, 70B)
  - Mistral (7B, 8x7B, 8x22B)
  - CodeLlama (7B, 13B, 34B)
  - Gemma (2B, 7B, 9B)
  - And many more!

- **Hugging Face Models** (Cloud Inference):
  - Microsoft Phi-3 Mini (4K Instruct)
  - HuggingFace Zephyr 7B Beta
  - Meta Llama 2 7B Chat
  - And thousands more!

- **Mock Model** (Demo Mode):
  - Fallback for testing and demonstration

### 💬 **Advanced Chat Features**
- **Conversation Memory**: Maintains context across multiple turns
- **Streaming Responses**: Real-time response generation
- **Custom System Prompts**: Configure AI personality and behavior
- **Model Parameters**: Adjustable temperature, max tokens, and more
- **Chat History**: Persistent conversation tracking
- **Error Handling**: Graceful fallbacks and error recovery

### 🎨 **User Interfaces**
- **Streamlit Web App**: Beautiful, interactive web interface
- **Command Line Interface**: Terminal-based chat experience
- **Setup Script**: Automated installation and configuration

## 🚀 Quick Start

### 1. **Installation**

```bash
# Clone the repository
git clone https://github.com/ByteBookPro/langchain-demo-app.git
cd langchain-demo-app

# Install dependencies
pip install -r requirements.txt
# OR using uv (recommended)
uv sync
```

### 2. **Run the Chatbot**

#### **Web Interface (Streamlit)**
```bash
streamlit run chatbot_app.py
```
Access at: `http://localhost:8501`

#### **Command Line Interface**
```bash
python chatbot_cli.py
```

#### **Setup Assistant**
```bash
python setup_chatbot.py
```

## 🔧 Setup Instructions

### **Option 1: Ollama (Local Models)**

Ollama allows you to run powerful LLMs locally on your machine.

#### **Installation:**
```bash
# macOS
brew install ollama

# Linux
curl -fsSL https://ollama.com/install.sh | sh

# Windows
# Download from https://ollama.com/download
```

#### **Download Models:**
```bash
# Popular models
ollama pull llama3.1
ollama pull mistral
ollama pull codellama
ollama pull gemma

# Start Ollama service
ollama serve
```

#### **Benefits:**
- ✅ **Privacy**: Data stays on your machine
- ✅ **No API costs**: Free to use
- ✅ **Offline**: Works without internet
- ✅ **Customizable**: Fine-tune models locally

### **Option 2: Hugging Face (Cloud Models)**

Hugging Face provides access to thousands of pre-trained models.

#### **Setup:**
1. Get a free token: https://huggingface.co/settings/tokens
2. Set environment variable:
```bash
export HUGGINGFACEHUB_API_TOKEN="your_token_here"
```

#### **Benefits:**
- ✅ **Variety**: Access to thousands of models
- ✅ **Latest**: Always up-to-date models
- ✅ **No local resources**: Runs in the cloud
- ✅ **Easy setup**: Just need an API token

## 📱 Usage Examples

### **Web Interface**

1. **Select Model**: Choose from available LLMs in the sidebar
2. **Configure Parameters**: Adjust temperature, max tokens, system prompt
3. **Start Chatting**: Type messages and get AI responses
4. **View Stats**: Monitor conversation metrics

### **Command Line Interface**

```bash
🤖 LangChain Open Source Chatbot
==================================================
Welcome! This chatbot supports multiple open-source LLMs.

📋 Available Models:
  1. 🔄 Mock Model (Demo Mode)
  2. ✅ Ollama Llama 3.1 (Local)
  3. ✅ Ollama Mistral (Local)
  4. ✅ Hugging Face Phi-3 Mini
  5. ✅ Hugging Face Zephyr 7B

🤖 Select AI Model:
Enter model number (1-5): 2

💬 Starting chat session...
Type your message and press Enter. Type '/quit' to exit.

👤 You: Hello! Can you help me with Python programming?
🤖 AI: Hello! I'd be happy to help you with Python programming! 
I can assist with various topics including syntax, data structures, 
algorithms, libraries, debugging, and best practices. What specific 
aspect of Python would you like to work on?

👤 You: /help
# Shows help menu

👤 You: /model
# Change AI model

👤 You: /clear
# Clear chat history

👤 You: /quit
# Exit chatbot
```

## 🏗️ Architecture

### **Core Components**

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   User Input    │───▶│  LangChain      │───▶│   LLM Provider  │
│                 │    │   Framework     │    │                 │
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │  Memory Store    │
                       │  (Conversation   │
                       │   History)       │
                       └─────────────────┘
```

### **File Structure**

```
langchain-demo-app/
├── chatbot_app.py          # Streamlit web interface
├── chatbot_cli.py          # Command line interface
├── setup_chatbot.py        # Setup and configuration script
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── app.py                 # Original LangChain demos
├── demo_app.py            # Command line demos
├── test_suite.py          # Comprehensive tests
└── deployment files...
```

## 🔧 Configuration

### **Environment Variables**

```bash
# Hugging Face (optional)
export HUGGINGFACEHUB_API_TOKEN="your_token"

# OpenAI (optional, for comparison)
export OPENAI_API_KEY="your_key"

# Anthropic (optional, for comparison)
export ANTHROPIC_API_KEY="your_key"
```

### **Model Parameters**

- **Temperature**: Controls randomness (0.0 = deterministic, 2.0 = very random)
- **Max Tokens**: Maximum response length
- **System Prompt**: Defines AI personality and behavior
- **Streaming**: Real-time response generation

## 🧪 Testing

### **Run Test Suite**
```bash
python test_suite.py
```

### **Expected Output**
```
🚀 LangChain Comprehensive Test Suite
==================================================
✅ Passed: 9
❌ Failed: 0
📈 Success Rate: 100.0%

🎉 All tests passed! LangChain is ready to use!
```

## 🚀 Deployment

### **Local Development**
```bash
# Web interface
streamlit run chatbot_app.py

# CLI interface
python chatbot_cli.py
```

### **Docker Deployment**
```bash
# Build image
docker build -t langchain-chatbot .

# Run container
docker run -p 8501:8501 langchain-chatbot
```

### **Streamlit Cloud**
1. Push to GitHub repository
2. Connect to Streamlit Cloud
3. Deploy with `chatbot_app.py` as main file

## 📊 Performance Comparison

| Model | Size | Speed | Quality | Use Case |
|-------|------|-------|---------|----------|
| Llama 3.1 7B | 7B | Fast | High | General chat |
| Mistral 7B | 7B | Fast | High | Code & reasoning |
| Phi-3 Mini | 3.8B | Very Fast | Good | Lightweight tasks |
| CodeLlama 7B | 7B | Fast | High | Code generation |
| Gemma 7B | 7B | Fast | Good | Multilingual |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `python test_suite.py`
5. Submit a pull request

## 📚 Resources

### **Documentation**
- [LangChain Documentation](https://python.langchain.com/)
- [Ollama Documentation](https://ollama.com/docs)
- [Hugging Face Hub](https://huggingface.co/docs/hub)

### **Model Resources**
- [Ollama Model Library](https://ollama.com/library)
- [Hugging Face Models](https://huggingface.co/models)
- [Model Comparison](https://huggingface.co/spaces/HuggingFaceH4/open_llm_leaderboard)

### **Community**
- [LangChain Discord](https://discord.gg/langchain)
- [Ollama Community](https://github.com/ollama/ollama/discussions)
- [Hugging Face Forums](https://discuss.huggingface.co/)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **LangChain Team** for the amazing framework
- **Ollama Team** for local LLM inference
- **Hugging Face Team** for model hosting
- **Open Source Community** for all the models and tools

## 🔮 Future Enhancements

- [ ] **RAG Integration**: Add retrieval-augmented generation
- [ ] **Tool Calling**: Enable function calling capabilities
- [ ] **Multi-modal**: Support for images and documents
- [ ] **Voice Interface**: Speech-to-text and text-to-speech
- [ ] **Model Fine-tuning**: Custom model training
- [ ] **API Endpoints**: REST API for integration
- [ ] **Database Storage**: Persistent chat history
- [ ] **User Authentication**: Multi-user support

---

**Made with ❤️ using LangChain, Ollama, and Hugging Face**

*Start building amazing AI applications today!* 🚀
