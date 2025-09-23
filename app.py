import streamlit as st
import os
from typing import List

from langchain_core.documents import Document
from langchain_core.embeddings import FakeEmbeddings
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate, PromptTemplate
from langchain_core.tools import tool
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Page configuration
st.set_page_config(
    page_title="LangChain Demo",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Title and description
st.title("🚀 LangChain Demo Application")
st.markdown("""
This interactive demo showcases various LangChain features including:
- Prompt templates and chains
- Document processing and text splitting
- Vector stores and similarity search
- Tool creation and usage
- Advanced document handling

All examples use mock/fake components for demonstration purposes.
""")

# Sidebar
st.sidebar.title("Demo Options")
demo_choice = st.sidebar.selectbox(
    "Choose a demo:",
    [
        "Prompt Templates",
        "Document Processing",
        "Vector Store & Retrieval",
        "Tools",
        "Advanced Features",
    ],
)

# Demo 1: Prompt Templates
if demo_choice == "Prompt Templates":
    st.header("🔧 Prompt Templates")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Simple Prompt Template")
        question = st.text_input("Enter a question:", "What is the capital of France?")

        prompt = PromptTemplate.from_template(
            "You are a helpful assistant. Answer this question: {question}"
        )

        formatted_prompt = prompt.format(question=question)
        st.text_area("Formatted Prompt:", formatted_prompt, height=100)

    with col2:
        st.subheader("Chat Prompt Template")
        country = st.text_input("Enter a country:", "Japan")

        chat_prompt = ChatPromptTemplate.from_messages(
            [
                SystemMessage(content="You are a helpful geography tutor."),
                HumanMessage(content="What is the capital of {country}?"),
            ]
        )

        formatted_chat = chat_prompt.format_messages(country=country)
        st.text_area(
            "Chat Messages:",
            "\n".join(
                [f"{type(msg).__name__}: {msg.content}" for msg in formatted_chat]
            ),
            height=100,
        )

# Demo 2: Document Processing
elif demo_choice == "Document Processing":
    st.header("📄 Document Processing")

    # Sample documents
    documents = [
        Document(
            page_content="Paris is the capital and largest city of France.",
            metadata={"source": "geography.txt", "topic": "cities"},
        ),
        Document(
            page_content="Tokyo is the capital of Japan and one of the world's largest cities.",
            metadata={"source": "geography.txt", "topic": "cities"},
        ),
        Document(
            page_content="Machine learning is a subset of artificial intelligence.",
            metadata={"source": "ai.txt", "topic": "technology"},
        ),
    ]

    st.subheader("Sample Documents")
    for i, doc in enumerate(documents, 1):
        with st.expander(f"Document {i}: {doc.page_content[:30]}..."):
            st.write(f"**Content:** {doc.page_content}")
            st.write(f"**Metadata:** {doc.metadata}")

    st.subheader("Text Splitting")
    chunk_size = st.slider("Chunk Size:", 20, 100, 50)
    chunk_overlap = st.slider("Chunk Overlap:", 0, 20, 10)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap
    )

    split_docs = text_splitter.split_documents(documents)

    st.write(f"Split into **{len(split_docs)}** chunks:")
    for i, doc in enumerate(split_docs, 1):
        st.write(f"{i}. {doc.page_content}")

# Demo 3: Vector Store & Retrieval
elif demo_choice == "Vector Store & Retrieval":
    st.header("🔍 Vector Store & Retrieval")

    # Create documents
    documents = [
        Document(page_content="Python is a programming language."),
        Document(page_content="Machine learning uses algorithms to learn from data."),
        Document(page_content="Paris is the capital of France."),
        Document(page_content="Artificial intelligence mimics human intelligence."),
        Document(page_content="Data science combines statistics and programming."),
        Document(page_content="London is the capital of England."),
    ]

    st.subheader("Document Collection")
    st.write(f"Created **{len(documents)}** documents:")
    for i, doc in enumerate(documents, 1):
        st.write(f"{i}. {doc.page_content}")

    # Create embeddings and vector store
    embeddings = FakeEmbeddings(size=10)
    vectorstore = InMemoryVectorStore.from_documents(documents, embeddings)

    st.subheader("Similarity Search")
    query = st.text_input("Enter your search query:", "What is programming?")
    k = st.slider("Number of results:", 1, 6, 2)

    if st.button("Search"):
        retrieved_docs = vectorstore.similarity_search(query, k=k)

        st.write(f"**Query:** {query}")
        st.write("**Retrieved documents:**")
        for i, doc in enumerate(retrieved_docs, 1):
            st.write(f"{i}. {doc.page_content}")

# Demo 4: Tools
elif demo_choice == "Tools":
    st.header("🛠️ Tools")

    @tool
    def get_weather(city: str) -> str:
        """Get the current weather for a city."""
        weather_data = {
            "Paris": "Sunny, 22°C",
            "Tokyo": "Cloudy, 18°C",
            "New York": "Rainy, 15°C",
            "London": "Foggy, 12°C",
            "Sydney": "Hot, 28°C",
        }
        return weather_data.get(city, f"Weather data not available for {city}")

    @tool
    def calculate(expression: str) -> str:
        """Calculate a mathematical expression safely."""
        try:
            allowed_chars = set("0123456789+-*/.() ")
            if all(c in allowed_chars for c in expression):
                result = eval(expression)
                return f"Result: {result}"
            else:
                return "Invalid expression"
        except:
            return "Error calculating expression"

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Weather Tool")
        city = st.selectbox(
            "Select a city:", ["Paris", "Tokyo", "New York", "London", "Sydney"]
        )

        if st.button("Get Weather"):
            weather = get_weather.invoke({"city": city})
            st.success(f"**{city} weather:** {weather}")

    with col2:
        st.subheader("Calculator Tool")
        expression = st.text_input("Enter math expression:", "2 + 2")

        if st.button("Calculate"):
            result = calculate.invoke({"expression": expression})
            st.success(result)

# Demo 5: Advanced Features
elif demo_choice == "Advanced Features":
    st.header("🚀 Advanced Features")

    st.subheader("Document with Rich Metadata")
    doc = Document(
        page_content="LangChain is a framework for developing applications powered by large language models.",
        metadata={
            "author": "LangChain Team",
            "version": "0.3.27",
            "category": "framework",
            "tags": ["AI", "LLM", "Python"],
            "created": "2024",
        },
    )

    st.write("**Document Content:**")
    st.write(doc.page_content)
    st.write("**Document Metadata:**")
    st.json(doc.metadata)

    st.subheader("Embeddings Demo")
    embeddings = FakeEmbeddings(size=5)

    query_text = st.text_input("Enter text for embedding:", "What is LangChain?")

    if st.button("Generate Embedding"):
        query_embedding = embeddings.embed_query(query_text)
        doc_embedding = embeddings.embed_documents([query_text])

        st.write(f"**Query:** {query_text}")
        st.write(f"**Embedding dimension:** {len(query_embedding)}")
        st.write(f"**Embedding vector:** {query_embedding}")

    st.subheader("Advanced Text Splitting")
    long_text = st.text_area(
        "Enter long text to split:",
        "This is a long text that needs to be split into smaller chunks. " * 10,
        height=100,
    )

    col1, col2 = st.columns(2)

    with col1:
        chunk_size = st.slider("Chunk Size:", 50, 200, 100)
        chunk_overlap = st.slider("Chunk Overlap:", 0, 50, 20)

    with col2:
        separators = st.multiselect(
            "Separators (in order of priority):",
            ["\n\n", "\n", " ", ""],
            default=["\n\n", "\n", " "],
        )

    if st.button("Split Text"):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size, chunk_overlap=chunk_overlap, separators=separators
        )

        chunks = splitter.split_text(long_text)

        st.write(f"Split into **{len(chunks)}** chunks:")
        for i, chunk in enumerate(chunks, 1):
            with st.expander(f"Chunk {i} ({len(chunk)} chars)"):
                st.write(chunk)

# Footer
st.markdown("---")
st.markdown("""
### 🎉 LangChain Installation Complete!

**Available Packages:**
- `langchain-core`: Base abstractions and interfaces
- `langchain`: Main implementation with chains and agents
- `langchain-openai`: OpenAI integration
- `langchain-anthropic`: Anthropic integration
- `langchain-community`: Community integrations
- `langchain-text-splitters`: Text processing utilities

**Next Steps:**
1. Set up API keys for real LLM providers
2. Explore the `cookbook/` directory for more examples
3. Check the documentation at https://python.langchain.com/
4. Build your own LangChain applications!

**Version Info:**
- LangChain: 0.3.27
- LangChain Core: 0.3.76
""")
