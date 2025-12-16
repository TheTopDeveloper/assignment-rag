# 🚀 RAG Assessment Cheat Sheet

Quick copy-paste snippets for common tasks in your 90-minute assessment.

---

## ⚡ Ultra-Fast Setup (Copy-Paste)

### Installation with uv (10-100x faster!)
```bash
# Install uv first (if not installed)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install all dependencies (FAST!)
uv pip install -r requirements.txt

# Or create venv + install in one go
uv venv && source .venv/bin/activate && uv pip install -r requirements.txt
```

### Installation with pip (slower alternative)
```bash
pip install -r requirements.txt
```

---

## ⚡ Ultra-Fast Setup (Copy-Paste)

### Option 1: Complete Pipeline in 10 Lines
```python
from document_loader import DocumentLoader
from chunking_strategies import ChunkingStrategy
from vector_store_setup import VectorStoreManager, EmbeddingsManager, create_retriever
from retrieval_chain import RAGChainBuilder
from langchain_openai import ChatOpenAI

docs = DocumentLoader.load_pdf("file.pdf")
chunks = ChunkingStrategy.recursive_split(docs)
embeddings = EmbeddingsManager.get_openai_embeddings()
vectorstore = VectorStoreManager.create_chroma(chunks, embeddings)
retriever = create_retriever(vectorstore, k=4)
llm = ChatOpenAI(model="gpt-4o-mini")
chain = RAGChainBuilder.create_basic_qa_chain(llm, retriever)

response = chain({"query": "Your question here"})
print(response["result"])
```

### Option 2: With Gradio UI (15 Lines)
```python
import gradio as gr
# ... (setup code from above) ...

def answer(question):
    response = chain({"query": question})
    return response["result"]

gr.Interface(
    fn=answer,
    inputs=gr.Textbox(label="Question"),
    outputs=gr.Textbox(label="Answer"),
    title="RAG Q&A System"
).launch()
```

---

## 📄 Document Loading

### Single File
```python
from document_loader import DocumentLoader

# Auto-detect type
docs = DocumentLoader.load_auto("file.pdf")

# Specific types
docs = DocumentLoader.load_pdf("file.pdf")
docs = DocumentLoader.load_txt("file.txt")
docs = DocumentLoader.load_docx("file.docx")
docs = DocumentLoader.load_csv("data.csv")
```

### Multiple Files
```python
import os

all_docs = []
for file in os.listdir("./data"):
    if file.endswith(".pdf"):
        docs = DocumentLoader.load_pdf(f"./data/{file}")
        all_docs.extend(docs)
```

### From URLs
```python
# Single URL
docs = DocumentLoader.load_from_url("https://example.com/article")

# Multiple URLs
urls = ["https://example.com/1", "https://example.com/2"]
docs = DocumentLoader.load_from_urls(urls)
```

### Uploaded Files (Gradio)
```python
def process_file(file):
    docs = DocumentLoader.load_auto(file.name)
    return f"Loaded {len(docs)} documents"

gr.Interface(
    fn=process_file,
    inputs=gr.File(file_types=[".pdf", ".txt", ".docx"]),
    outputs="text"
).launch()
```

---

## ✂️ Text Chunking

### Basic (Recommended)
```python
from chunking_strategies import ChunkingStrategy

chunks = ChunkingStrategy.recursive_split(
    docs,
    chunk_size=1000,
    chunk_overlap=200
)
```

### Using Presets
```python
from chunking_strategies import CHUNK_CONFIGS

# Options: general, code, legal, chat, technical
config = CHUNK_CONFIGS["general"]
chunks = ChunkingStrategy.recursive_split(docs, **config)
```

### Custom Settings
```python
# For long technical docs
chunks = ChunkingStrategy.recursive_split(docs, chunk_size=1500, chunk_overlap=300)

# For chat/short responses
chunks = ChunkingStrategy.recursive_split(docs, chunk_size=500, chunk_overlap=50)
```

---

## 🗄️ Vector Stores

### Chroma (Local, Persistent)
```python
from vector_store_setup import VectorStoreManager, EmbeddingsManager

embeddings = EmbeddingsManager.get_openai_embeddings()

# Create new
vectorstore = VectorStoreManager.create_chroma(
    chunks,
    embeddings,
    persist_directory="./chroma_db"
)

# Load existing
vectorstore = VectorStoreManager.load_chroma(
    embeddings,
    persist_directory="./chroma_db"
)
```

### FAISS (In-Memory, Fast)
```python
# Create
vectorstore = VectorStoreManager.create_faiss(chunks, embeddings)

# Save (optional)
vectorstore = VectorStoreManager.create_faiss(
    chunks,
    embeddings,
    save_path="./faiss_index"
)

# Load
vectorstore = VectorStoreManager.load_faiss(embeddings, "./faiss_index")
```

### Free Embeddings (No API Key)
```python
# Use HuggingFace instead of OpenAI
embeddings = EmbeddingsManager.get_huggingface_embeddings()
vectorstore = VectorStoreManager.create_chroma(chunks, embeddings)
```

---

## 🔗 RAG Chains

### Simple Q&A
```python
from retrieval_chain import RAGChainBuilder
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

chain = RAGChainBuilder.create_basic_qa_chain(llm, retriever)

response = chain({"query": "What is this about?"})
print(response["result"])
print(response["source_documents"])  # See sources
```

### Conversational (With Memory)
```python
chain = RAGChainBuilder.create_conversational_chain(llm, retriever)

# First question
r1 = chain({"question": "What is the main topic?"})
print(r1["answer"])

# Follow-up (remembers context)
r2 = chain({"question": "Tell me more about that"})
print(r2["answer"])
```

### Custom Prompt
```python
from retrieval_chain import PromptTemplates

chain = RAGChainBuilder.create_custom_chain_with_prompt(
    llm,
    retriever,
    system_prompt=PromptTemplates.CONCISE  # or DETAILED, WITH_SOURCES
)

response = chain.invoke({"input": "Your question"})
print(response["answer"])
```

---

## 🎨 Gradio UIs

### Minimal Chat
```python
import gradio as gr

def chat(message, history):
    response = chain({"question": message})
    return response["answer"]

gr.ChatInterface(
    fn=chat,
    title="RAG Chatbot"
).launch()
```

### With File Upload
```python
def process_and_query(file, question):
    # Load and process
    docs = DocumentLoader.load_auto(file.name)
    chunks = ChunkingStrategy.recursive_split(docs)
    embeddings = EmbeddingsManager.get_openai_embeddings()
    vectorstore = VectorStoreManager.create_chroma(chunks, embeddings)
    retriever = vectorstore.as_retriever()
    
    # Query
    llm = ChatOpenAI(model="gpt-4o-mini")
    chain = RAGChainBuilder.create_basic_qa_chain(llm, retriever)
    response = chain({"query": question})
    
    return response["result"]

gr.Interface(
    fn=process_and_query,
    inputs=[
        gr.File(label="Upload Document"),
        gr.Textbox(label="Question")
    ],
    outputs=gr.Textbox(label="Answer")
).launch()
```

### Multi-Step Interface
```python
with gr.Blocks() as demo:
    gr.Markdown("# RAG System")
    
    with gr.Tab("1. Upload"):
        file_input = gr.File(label="Upload PDF")
        upload_btn = gr.Button("Process")
        status = gr.Textbox(label="Status")
    
    with gr.Tab("2. Query"):
        question = gr.Textbox(label="Question")
        answer = gr.Textbox(label="Answer")
        submit_btn = gr.Button("Ask")
    
    upload_btn.click(process_file, inputs=file_input, outputs=status)
    submit_btn.click(query, inputs=question, outputs=answer)

demo.launch()
```

---

## 🔍 Retrieval Strategies

### Basic Similarity
```python
retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 4}
)
```

### MMR (Diverse Results)
```python
retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 4, "fetch_k": 20}
)
```

### With Score Threshold
```python
retriever = vectorstore.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={"k": 4, "score_threshold": 0.5}
)
```

---

## 🛠️ Error Handling

### Wrap Everything
```python
try:
    docs = DocumentLoader.load_pdf("file.pdf")
    chunks = ChunkingStrategy.recursive_split(docs)
    # ... rest of pipeline
    return "✅ Success!"
except Exception as e:
    return f"❌ Error: {str(e)}"
```

### Check API Keys
```python
import os

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY not found. Set it in .env file")
```

### Validate Inputs
```python
def process_file(file):
    if file is None:
        return "Please upload a file first"
    
    if not file.name.endswith(('.pdf', '.txt', '.docx')):
        return "Unsupported file type"
    
    # Process...
```

---

## ⏱️ Time-Saving Shortcuts

### Quick Test Script
```python
# Save as test_setup.py
from document_loader import DocumentLoader
from chunking_strategies import ChunkingStrategy

print("Testing imports... ✓")

# Create sample doc
test_doc = [type('Doc', (), {'page_content': 'Test content', 'metadata': {}})()]
chunks = ChunkingStrategy.recursive_split(test_doc)
print(f"Chunking works! Got {len(chunks)} chunks ✓")

print("\n🎉 Everything works!")
```

### Environment Check
```python
import os

required_vars = ["OPENAI_API_KEY"]
missing = [var for var in required_vars if not os.getenv(var)]

if missing:
    print(f"❌ Missing: {', '.join(missing)}")
else:
    print("✅ All API keys found!")
```

---

## 🎯 Assessment-Specific Tips

### If They Want CSV Analysis
```python
import pandas as pd

docs = DocumentLoader.load_csv("data.csv")
# Chunk and process as normal
```

### If They Want Web Scraping
```python
urls = ["https://docs.example.com/page1", "https://docs.example.com/page2"]
docs = DocumentLoader.load_from_urls(urls)
```

### If They Want Code Analysis
```python
from chunking_strategies import CHUNK_CONFIGS

# Use larger chunks for code
chunks = ChunkingStrategy.recursive_split(docs, **CHUNK_CONFIGS["code"])
```

### If They Want Citations
```python
chain = RAGChainBuilder.create_chain_with_citations(llm, retriever)

response = chain.invoke({"input": "Question"})
# Will include source citations in answer
```

---

## 🐛 Common Bugs & Fixes

### "No module named 'chromadb'"
```bash
# With uv (fast)
uv pip install chromadb

# With pip
pip install chromadb
```

### "uv: command not found"
```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or use pip as fallback
pip install -r requirements.txt
```

### "API rate limit exceeded"
```python
# Use cheaper model
llm = ChatOpenAI(model="gpt-3.5-turbo")  # Instead of gpt-4
```

### "Out of memory"
```python
# Use smaller chunks or fewer documents
chunks = ChunkingStrategy.recursive_split(docs[:10])  # First 10 docs only
```

### "Too many tokens"
```python
# Retrieve fewer chunks
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})  # Instead of 4
```

### Quick package installs during assessment
```bash
# Install missing package quickly with uv
uv pip install package-name

# Or with pip (slower)
pip install package-name
```

---

## 🏁 Final Checklist

Before submitting:
- [ ] Code runs without errors
- [ ] UI loads and displays correctly
- [ ] Can upload/process documents
- [ ] Can ask questions and get answers
- [ ] Sources/citations included (if required)
- [ ] Error messages are user-friendly
- [ ] Code has basic comments
- [ ] .env file instructions are clear

**Speed Tip**: If you used `uv` for setup, you saved ~4-5 minutes! ⚡

---

**Remember: Working > Perfect!** 

Good luck! 🚀
