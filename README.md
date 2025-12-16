# 📚 RAG Assessment Templates

**Quick-start templates for building RAG systems in 90 minutes or less!**

> ⚡ **NEW**: Use `uv` for 10-100x faster installs! See [UV_SETUP.md](UV_SETUP.md) for details.

## 🚀 Quick Setup (5 minutes)

### 1. Clone this repo
```bash
git clone <your-repo-url>
cd rag-assessment-templates
```

### 2. Install dependencies
```bash
# Using uv (FAST! Recommended)
uv pip install -r requirements.txt

# Or using pip (slower)
pip install -r requirements.txt
```

### 3. Set up environment variables
```bash
# Copy template
cp .env.template .env

# Edit .env and add your API key
# At minimum, you need OPENAI_API_KEY
```

### 4. Run the app
```bash
python app.py
```

**That's it!** Open http://localhost:7860 in your browser.

---

## ⚡ Using uv (Recommended)

`uv` is **10-100x faster** than pip! Here's how to use it:

### Install uv
```bash
# On macOS/Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# On Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Or with pip
pip install uv
```

### Quick Commands
```bash
# Install all dependencies
uv pip install -r requirements.txt

# Install single package
uv pip install langchain

# Create virtual environment (optional)
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Sync dependencies (faster than install)
uv pip sync requirements.txt
```

---

## 📁 Project Structure

```
rag-assessment-templates/
├── requirements.txt           # All dependencies
├── .env.template             # API keys template
├── document_loader.py        # Load PDF, TXT, DOCX, CSV, URLs
├── chunking_strategies.py    # Different text splitting methods
├── vector_store_setup.py     # Chroma, FAISS, Pinecone setup
├── retrieval_chain.py        # RAG chain implementations
├── app.py                    # Gradio UI (main entry point)
└── README.md                 # This file
```

---

## 🎯 Common Use Cases

### Basic Q&A System
```python
from document_loader import DocumentLoader
from chunking_strategies import ChunkingStrategy
from vector_store_setup import VectorStoreManager, EmbeddingsManager
from retrieval_chain import RAGChainBuilder

# 1. Load documents
docs = DocumentLoader.load_pdf("sample.pdf")

# 2. Chunk
chunks = ChunkingStrategy.recursive_split(docs, chunk_size=1000)

# 3. Create vector store
embeddings = EmbeddingsManager.get_openai_embeddings()
vectorstore = VectorStoreManager.create_chroma(chunks, embeddings)
retriever = vectorstore.as_retriever()

# 4. Create QA chain
from langchain_openai import ChatOpenAI
llm = ChatOpenAI(model="gpt-4o-mini")
chain = RAGChainBuilder.create_basic_qa_chain(llm, retriever)

# 5. Query
response = chain({"query": "What is this document about?"})
print(response["result"])
```

### Conversational RAG
```python
# Use conversational chain for multi-turn chat
chain = RAGChainBuilder.create_conversational_chain(llm, retriever)

# First question
response1 = chain({"question": "What is the main topic?"})

# Follow-up (maintains context)
response2 = chain({"question": "Can you elaborate on that?"})
```

### Load from URLs
```python
urls = [
    "https://example.com/article1",
    "https://example.com/article2"
]
docs = DocumentLoader.load_from_urls(urls)
chunks = ChunkingStrategy.recursive_split(docs)
# ... continue as above
```

---

## ⚙️ Configuration Options

### In `app.py`, modify these variables:

```python
# LLM Options
LLM_PROVIDER = "openai"  # or "anthropic"
OPENAI_MODEL = "gpt-4o-mini"  # or "gpt-3.5-turbo" (cheaper)
ANTHROPIC_MODEL = "claude-3-5-sonnet-20241022"

# Embedding Options
EMBEDDING_PROVIDER = "openai"  # or "huggingface" (free)
EMBEDDING_MODEL = "text-embedding-3-small"

# Vector Store Options
VECTOR_STORE = "chroma"  # or "faiss"

# Chunking Options
CHUNK_CONFIG = CHUNK_CONFIGS["general"]  # or "code", "legal", "chat", "technical"

# Retrieval Options
SEARCH_TYPE = "similarity"  # or "mmr" (for diversity)
TOP_K = 4  # Number of chunks to retrieve
```

---

## 🔧 Module Usage

### DocumentLoader
```python
from document_loader import DocumentLoader

# Auto-detect file type
docs = DocumentLoader.load_auto("file.pdf")

# Specific loaders
docs = DocumentLoader.load_pdf("file.pdf")
docs = DocumentLoader.load_txt("file.txt")
docs = DocumentLoader.load_docx("file.docx")
docs = DocumentLoader.load_csv("file.csv")

# From web
docs = DocumentLoader.load_from_url("https://example.com")

# Entire directory
docs = DocumentLoader.load_directory("./data", glob_pattern="**/*.pdf")
```

### ChunkingStrategy
```python
from chunking_strategies import ChunkingStrategy, CHUNK_CONFIGS

# Recommended: Recursive split
chunks = ChunkingStrategy.recursive_split(docs, chunk_size=1000, chunk_overlap=200)

# Use preset configs
config = CHUNK_CONFIGS["technical"]  # Options: general, code, legal, chat, technical
chunks = ChunkingStrategy.recursive_split(docs, **config)

# Token-based (respects LLM token limits)
chunks = ChunkingStrategy.token_split(docs, chunk_size=500)

# Semantic (slower but smarter)
chunks = ChunkingStrategy.semantic_split(docs)
```

### VectorStoreManager
```python
from vector_store_setup import VectorStoreManager, EmbeddingsManager

# Get embeddings
embeddings = EmbeddingsManager.get_openai_embeddings()
# Or free alternative:
# embeddings = EmbeddingsManager.get_huggingface_embeddings()

# Create Chroma (persistent, local)
vectorstore = VectorStoreManager.create_chroma(
    chunks, 
    embeddings,
    persist_directory="./chroma_db"
)

# Create FAISS (fast, in-memory)
vectorstore = VectorStoreManager.create_faiss(chunks, embeddings)

# Create retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 4})
```

### RAGChainBuilder
```python
from retrieval_chain import RAGChainBuilder, PromptTemplates

# Basic QA
chain = RAGChainBuilder.create_basic_qa_chain(llm, retriever)

# Conversational (maintains history)
chain = RAGChainBuilder.create_conversational_chain(llm, retriever)

# Custom prompt
custom_prompt = PromptTemplates.DETAILED  # or CONCISE, WITH_SOURCES, etc.
chain = RAGChainBuilder.create_custom_chain_with_prompt(
    llm, 
    retriever,
    system_prompt=custom_prompt
)

# With citations
chain = RAGChainBuilder.create_chain_with_citations(llm, retriever)
```

---

## 💡 Tips for the Assessment

### Time Management (90 mins)
1. **0-5 min**: Read requirements, understand what's being asked
2. **5-15 min**: Set up environment, clone templates, install deps
3. **15-65 min**: Build solution (adapt templates to requirements)
4. **65-85 min**: Test thoroughly, fix bugs
5. **85-90 min**: Final review, add comments

### Quick Wins
- **Start with `app.py`** - it's a complete working example
- **Use Gradio** - Much faster than Streamlit for demos
- **Stick to defaults** - OpenAI + Chroma + default chunking works for most cases
- **Test locally first** - Don't debug in their IDE

### Common Gotchas
- ✅ Always check API keys are set
- ✅ Test with small documents first
- ✅ Handle errors gracefully (try-except blocks)
- ✅ Keep chunks reasonable size (1000-1500 chars)
- ✅ Don't over-engineer - simple solutions work best

### If You Get Stuck
1. Check the examples in each module's `if __name__ == "__main__"` block
2. Refer to the docstrings - they have usage hints
3. Use print statements to debug
4. Fall back to simpler approaches if needed

---

## 🔑 API Keys

You'll need at least one of these:

### OpenAI (Recommended)
- Get key: https://platform.openai.com/api-keys
- Good for: LLM + Embeddings
- Cost: ~$0.50-2 for typical assessment

### Anthropic (Alternative LLM)
- Get key: https://console.anthropic.com/
- Good for: Alternative to OpenAI LLM
- Use Claude models

### HuggingFace (Free Embeddings)
- No API key needed!
- Good for: Free embeddings (runs locally)
- Slower but no cost

---

## 🧪 Testing Your Setup

Run this quick test:
```bash
python -c "
from document_loader import DocumentLoader
from chunking_strategies import ChunkingStrategy
from vector_store_setup import EmbeddingsManager
print('✅ All imports successful!')
print('✅ Templates ready to use!')
"
```

---

## 🆘 Troubleshooting

### "Module not found"
```bash
# With uv (fast)
uv pip install -r requirements.txt

# With pip
pip install -r requirements.txt
```

### "uv: command not found"
```bash
# Install uv (10-100x faster than pip!)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or use pip as fallback
pip install -r requirements.txt

# See UV_SETUP.md for detailed instructions
```

### "API key not found"
```bash
# Make sure .env file exists and has your key
export OPENAI_API_KEY="your-key-here"
```

### "Chroma database locked"
```bash
# Delete and recreate
rm -rf ./chroma_db
```

### Gradio won't open
```bash
# Try different port
# In app.py, change: server_port=7860 to server_port=7861
```

---

## 📚 Additional Resources

- [LangChain Docs](https://python.langchain.com/)
- [Chroma Docs](https://docs.trychroma.com/)
- [Gradio Docs](https://www.gradio.app/docs)
- [OpenAI API Docs](https://platform.openai.com/docs)

---

## 🎓 Good Luck!

Remember: **Simple and working beats complex and broken** in assessments!

Focus on:
1. ✅ Meeting the requirements
2. ✅ Clean, readable code
3. ✅ Working demo
4. ✅ Error handling

You've got this! 💪
