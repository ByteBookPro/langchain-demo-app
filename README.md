# LangChain Demo Application

A comprehensive demonstration of LangChain capabilities including prompt templates, document processing, vector stores, tools, and advanced features.

## 🚀 Live Demo

This application is deployed on Streamlit Cloud and showcases various LangChain features:

- **Prompt Templates**: Interactive prompt creation and formatting
- **Document Processing**: Text splitting with adjustable parameters
- **Vector Store & Retrieval**: Similarity search with custom queries
- **Tools**: Weather and calculator tools demonstration
- **Advanced Features**: Embeddings, metadata, and advanced text splitting

## 🛠️ Features

### Core LangChain Components
- ✅ Prompt Templates & Chat Prompts
- ✅ Document Processing & Text Splitting
- ✅ Vector Stores & Similarity Search
- ✅ Embeddings & Retrieval
- ✅ Tools & Function Calling
- ✅ Chain Composition
- ✅ Memory Management

### Partner Integrations
- ✅ OpenAI (23M+ downloads)
- ✅ Anthropic (4M+ downloads)
- ✅ Google Vertex AI (20M+ downloads)
- ✅ Groq, Fireworks, Mistral AI
- ✅ 750+ total integrations available

## 📦 Installation

### Using pip
```bash
pip install -r requirements.txt
```

### Using uv (recommended)
```bash
uv sync
```

## 🚀 Running Locally

### Streamlit App
```bash
streamlit run app.py
```

### Command Line Demo
```bash
python demo_app.py
```

### Test Suite
```bash
python test_suite.py
```

## 🌐 Deployment

### Streamlit Cloud
1. Fork this repository
2. Go to [Streamlit Cloud](https://share.streamlit.io/)
3. Connect your GitHub account
4. Deploy the app using `app.py` as the main file

### Docker
```bash
docker build -t langchain-demo .
docker run -p 8501:8501 langchain-demo
```

### Docker Compose
```bash
docker-compose up -d
```

## 📚 Documentation

- [LangChain Documentation](https://python.langchain.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [API Reference](https://python.langchain.com/api_reference/)

## 🔧 Configuration

### Environment Variables
```bash
# Optional: Set up API keys for real LLM providers
OPENAI_API_KEY=your_openai_key_here
ANTHROPIC_API_KEY=your_anthropic_key_here
LANGCHAIN_API_KEY=your_langchain_key_here
```

## 📊 Project Structure

```
├── app.py                 # Main Streamlit application
├── demo_app.py            # Command-line demo
├── test_suite.py          # Comprehensive test suite
├── requirements.txt       # Python dependencies
├── Dockerfile            # Container configuration
├── docker-compose.yml    # Multi-service setup
└── README.md             # This file
```

## 🧪 Testing

Run the comprehensive test suite:
```bash
python test_suite.py
```

Expected output:
```
🚀 LangChain Comprehensive Test Suite
==================================================
✅ Passed: 9
❌ Failed: 0
📈 Success Rate: 100.0%
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests to ensure everything works
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [LangChain Team](https://github.com/langchain-ai/langchain) for the amazing framework
- [Streamlit Team](https://github.com/streamlit/streamlit) for the web app platform
- The open-source community for all the integrations

## 📞 Support

- [LangChain Discord](https://discord.gg/langchain)
- [Streamlit Community](https://discuss.streamlit.io/)
- [GitHub Issues](https://github.com/your-username/langchain-demo/issues)

---

**Made with ❤️ using LangChain and Streamlit**