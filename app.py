"""
RAG Application with Gradio UI
Quick setup for assessment demos
"""

import os
import gradio as gr
from typing import List, Tuple
from dotenv import load_dotenv

# Import custom modules
from document_loader import DocumentLoader
from chunking_strategies import ChunkingStrategy, CHUNK_CONFIGS
from vector_store_setup import VectorStoreManager, EmbeddingsManager, create_retriever
from retrieval_chain import RAGChainBuilder, extract_sources

# Load environment variables
load_dotenv()

# =============================================================================
# CONFIGURATION - Modify these based on assessment requirements
# =============================================================================

# LLM Configuration
LLM_PROVIDER = "openai"  # Options: "openai", "anthropic"
OPENAI_MODEL = "gpt-4o-mini"  # Cheaper option: "gpt-3.5-turbo"
ANTHROPIC_MODEL = "claude-3-5-sonnet-20241022"

# Embedding Configuration
EMBEDDING_PROVIDER = "openai"  # Options: "openai", "huggingface"
EMBEDDING_MODEL = "text-embedding-3-small"

# Vector Store Configuration
VECTOR_STORE = "chroma"  # Options: "chroma", "faiss"
PERSIST_DIR = "./chroma_db"

# Chunking Configuration
CHUNK_CONFIG = CHUNK_CONFIGS["general"]  # Options: general, code, legal, chat, technical

# Retrieval Configuration
SEARCH_TYPE = "similarity"  # Options: "similarity", "mmr"
TOP_K = 4  # Number of chunks to retrieve

# =============================================================================
# INITIALIZE COMPONENTS
# =============================================================================

class RAGSystem:
    def __init__(self):
        self.vectorstore = None
        self.retriever = None
        self.chain = None
        self.chat_history = []
        
    def initialize_llm(self):
        """Initialize LLM based on provider"""
        if LLM_PROVIDER == "openai":
            from langchain_openai import ChatOpenAI
            return ChatOpenAI(
                model=OPENAI_MODEL,
                temperature=0,
                api_key=os.getenv("OPENAI_API_KEY")
            )
        elif LLM_PROVIDER == "anthropic":
            from langchain_anthropic import ChatAnthropic
            return ChatAnthropic(
                model=ANTHROPIC_MODEL,
                temperature=0,
                api_key=os.getenv("ANTHROPIC_API_KEY")
            )
    
    def initialize_embeddings(self):
        """Initialize embeddings based on provider"""
        if EMBEDDING_PROVIDER == "openai":
            return EmbeddingsManager.get_openai_embeddings(EMBEDDING_MODEL)
        elif EMBEDDING_PROVIDER == "huggingface":
            return EmbeddingsManager.get_huggingface_embeddings()
    
    def process_documents(self, files: List, urls: str = "") -> str:
        """Process uploaded files and URLs"""
        try:
            all_docs = []
            
            # Process uploaded files
            if files:
                for file in files:
                    docs = DocumentLoader.load_auto(file.name)
                    all_docs.extend(docs)
                    print(f"Loaded {len(docs)} documents from {file.name}")
            
            # Process URLs
            if urls.strip():
                url_list = [url.strip() for url in urls.split('\n') if url.strip()]
                if url_list:
                    docs = DocumentLoader.load_from_urls(url_list)
                    all_docs.extend(docs)
                    print(f"Loaded {len(docs)} documents from URLs")
            
            if not all_docs:
                return "❌ No documents loaded. Please upload files or provide URLs."
            
            # Chunk documents
            chunks = ChunkingStrategy.recursive_split(all_docs, **CHUNK_CONFIG)
            print(f"Created {len(chunks)} chunks")
            
            # Create embeddings
            embeddings = self.initialize_embeddings()
            
            # Create vector store
            if VECTOR_STORE == "chroma":
                self.vectorstore = VectorStoreManager.create_chroma(
                    documents=chunks,
                    embeddings=embeddings,
                    persist_directory=PERSIST_DIR
                )
            elif VECTOR_STORE == "faiss":
                self.vectorstore = VectorStoreManager.create_faiss(
                    documents=chunks,
                    embeddings=embeddings
                )
            
            # Create retriever
            self.retriever = create_retriever(
                vectorstore=self.vectorstore,
                search_type=SEARCH_TYPE,
                k=TOP_K
            )
            
            # Create RAG chain
            llm = self.initialize_llm()
            self.chain = RAGChainBuilder.create_conversational_chain(
                llm=llm,
                retriever=self.retriever,
                return_source_documents=True
            )
            
            return f"✅ Successfully processed {len(all_docs)} documents into {len(chunks)} chunks!"
            
        except Exception as e:
            return f"❌ Error: {str(e)}"
    
    def query(self, question: str, history: List[Tuple[str, str]]) -> Tuple[str, List[Tuple[str, str]]]:
        """Process a query and return response"""
        if not self.chain:
            return "Please upload documents first!", history
        
        try:
            # Query the chain
            response = self.chain({"question": question})
            answer = response["answer"]
            
            # Extract sources
            sources = extract_sources(response)
            if sources:
                answer += f"\n\n**Sources:**\n" + "\n".join([f"- {s}" for s in sources])
            
            # Update history
            history.append((question, answer))
            
            return "", history
            
        except Exception as e:
            error_msg = f"Error: {str(e)}"
            history.append((question, error_msg))
            return "", history
    
    def clear_history(self):
        """Clear chat history"""
        self.chat_history = []
        if self.chain and hasattr(self.chain, 'memory'):
            self.chain.memory.clear()
        return []


# =============================================================================
# GRADIO INTERFACE
# =============================================================================

def create_interface():
    """Create Gradio interface"""
    rag = RAGSystem()
    
    with gr.Blocks(title="RAG Q&A System", theme=gr.themes.Soft()) as demo:
        gr.Markdown("# 📚 RAG Question-Answering System")
        gr.Markdown("Upload documents or provide URLs, then ask questions!")
        
        with gr.Row():
            with gr.Column(scale=1):
                gr.Markdown("### 1️⃣ Upload Documents")
                
                files = gr.File(
                    label="Upload Files (PDF, TXT, DOCX, CSV)",
                    file_count="multiple",
                    file_types=[".pdf", ".txt", ".docx", ".csv"]
                )
                
                urls = gr.Textbox(
                    label="Or Enter URLs (one per line)",
                    placeholder="https://example.com/article1\nhttps://example.com/article2",
                    lines=3
                )
                
                process_btn = gr.Button("🚀 Process Documents", variant="primary")
                status = gr.Textbox(label="Status", interactive=False)
                
                gr.Markdown("### ⚙️ Configuration")
                gr.Markdown(f"""
                - **LLM:** {LLM_PROVIDER.upper()} ({OPENAI_MODEL if LLM_PROVIDER == 'openai' else ANTHROPIC_MODEL})
                - **Embeddings:** {EMBEDDING_PROVIDER.upper()}
                - **Vector Store:** {VECTOR_STORE.upper()}
                - **Chunks:** {CHUNK_CONFIG['chunk_size']} chars, {CHUNK_CONFIG['chunk_overlap']} overlap
                - **Retrieval:** Top {TOP_K} results
                """)
            
            with gr.Column(scale=2):
                gr.Markdown("### 2️⃣ Ask Questions")
                
                chatbot = gr.Chatbot(
                    label="Conversation",
                    height=400,
                    show_label=True
                )
                
                with gr.Row():
                    question = gr.Textbox(
                        label="Your Question",
                        placeholder="Ask a question about your documents...",
                        scale=4
                    )
                    submit_btn = gr.Button("Send", variant="primary", scale=1)
                
                clear_btn = gr.Button("🗑️ Clear Chat History")
        
        # Event handlers
        process_btn.click(
            fn=rag.process_documents,
            inputs=[files, urls],
            outputs=status
        )
        
        submit_btn.click(
            fn=rag.query,
            inputs=[question, chatbot],
            outputs=[question, chatbot]
        )
        
        question.submit(
            fn=rag.query,
            inputs=[question, chatbot],
            outputs=[question, chatbot]
        )
        
        clear_btn.click(
            fn=rag.clear_history,
            outputs=chatbot
        )
        
        gr.Markdown("---")
        gr.Markdown("💡 **Tip:** Make sure to set your API keys in `.env` file or environment variables!")
    
    return demo


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    # Check for API keys
    if not os.getenv("OPENAI_API_KEY") and LLM_PROVIDER == "openai":
        print("⚠️  Warning: OPENAI_API_KEY not found in environment variables")
    
    if not os.getenv("ANTHROPIC_API_KEY") and LLM_PROVIDER == "anthropic":
        print("⚠️  Warning: ANTHROPIC_API_KEY not found in environment variables")
    
    # Launch app
    demo = create_interface()
    demo.launch(
        share=False,  # Set to True to create public link
        server_name="0.0.0.0",
        server_port=7860
    )
