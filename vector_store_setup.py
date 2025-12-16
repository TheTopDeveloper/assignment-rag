"""
Vector Store Setup Module
Supports: Chroma, FAISS, Pinecone
"""

from typing import List, Optional
from langchain.schema import Document
from langchain.vectorstores import VectorStore


class VectorStoreManager:
    """Manage different vector store implementations"""
    
    @staticmethod
    def create_chroma(
        documents: List[Document],
        embeddings,
        collection_name: str = "rag_collection",
        persist_directory: Optional[str] = "./chroma_db"
    ) -> VectorStore:
        """
        Create Chroma vector store (RECOMMENDED - easy, local, persistent)
        """
        from langchain_community.vectorstores import Chroma
        
        vectorstore = Chroma.from_documents(
            documents=documents,
            embedding=embeddings,
            collection_name=collection_name,
            persist_directory=persist_directory
        )
        return vectorstore
    
    @staticmethod
    def load_chroma(
        embeddings,
        collection_name: str = "rag_collection",
        persist_directory: str = "./chroma_db"
    ) -> VectorStore:
        """Load existing Chroma database"""
        from langchain_community.vectorstores import Chroma
        
        return Chroma(
            collection_name=collection_name,
            embedding_function=embeddings,
            persist_directory=persist_directory
        )
    
    @staticmethod
    def create_faiss(
        documents: List[Document],
        embeddings,
        save_path: Optional[str] = None
    ) -> VectorStore:
        """
        Create FAISS vector store (FAST - in-memory, good for large datasets)
        """
        from langchain_community.vectorstores import FAISS
        
        vectorstore = FAISS.from_documents(
            documents=documents,
            embedding=embeddings
        )
        
        if save_path:
            vectorstore.save_local(save_path)
        
        return vectorstore
    
    @staticmethod
    def load_faiss(
        embeddings,
        folder_path: str,
        allow_dangerous_deserialization: bool = True
    ) -> VectorStore:
        """Load existing FAISS database"""
        from langchain_community.vectorstores import FAISS
        
        return FAISS.load_local(
            folder_path,
            embeddings,
            allow_dangerous_deserialization=allow_dangerous_deserialization
        )
    
    @staticmethod
    def create_pinecone(
        documents: List[Document],
        embeddings,
        index_name: str,
        api_key: str,
        environment: str
    ) -> VectorStore:
        """
        Create Pinecone vector store (CLOUD - managed, scalable)
        Requires: pinecone-client library
        """
        import pinecone
        from langchain_community.vectorstores import Pinecone
        
        # Initialize Pinecone
        pinecone.init(api_key=api_key, environment=environment)
        
        # Create index if it doesn't exist
        if index_name not in pinecone.list_indexes():
            pinecone.create_index(
                name=index_name,
                dimension=1536,  # OpenAI embedding dimension
                metric='cosine'
            )
        
        vectorstore = Pinecone.from_documents(
            documents=documents,
            embedding=embeddings,
            index_name=index_name
        )
        return vectorstore


class EmbeddingsManager:
    """Manage different embedding models"""
    
    @staticmethod
    def get_openai_embeddings(model: str = "text-embedding-3-small"):
        """
        OpenAI embeddings (RECOMMENDED - high quality, fast)
        Requires: OPENAI_API_KEY environment variable
        """
        from langchain_openai import OpenAIEmbeddings
        return OpenAIEmbeddings(model=model)
    
    @staticmethod
    def get_huggingface_embeddings(
        model_name: str = "sentence-transformers/all-MiniLM-L6-v2"
    ):
        """
        HuggingFace embeddings (FREE - runs locally, slower)
        Good for testing without API costs
        """
        from langchain_community.embeddings import HuggingFaceEmbeddings
        return HuggingFaceEmbeddings(model_name=model_name)
    
    @staticmethod
    def get_cohere_embeddings(model: str = "embed-english-v3.0"):
        """
        Cohere embeddings
        Requires: COHERE_API_KEY environment variable
        """
        from langchain_community.embeddings import CohereEmbeddings
        return CohereEmbeddings(model=model)


# Quick retriever setup
def create_retriever(
    vectorstore: VectorStore,
    search_type: str = "similarity",
    k: int = 4,
    score_threshold: Optional[float] = None
):
    """
    Create retriever from vector store
    
    search_type options:
    - "similarity": Standard similarity search
    - "mmr": Maximum Marginal Relevance (diverse results)
    - "similarity_score_threshold": Filter by score
    """
    if search_type == "similarity_score_threshold" and score_threshold:
        return vectorstore.as_retriever(
            search_type=search_type,
            search_kwargs={"k": k, "score_threshold": score_threshold}
        )
    elif search_type == "mmr":
        return vectorstore.as_retriever(
            search_type=search_type,
            search_kwargs={"k": k, "fetch_k": k * 2}
        )
    else:
        return vectorstore.as_retriever(
            search_type=search_type,
            search_kwargs={"k": k}
        )


# Quick usage example
if __name__ == "__main__":
    print("VectorStoreManager ready!")
    print("\nRecommended for quick setup:")
    print("1. Embeddings: OpenAI (text-embedding-3-small)")
    print("2. Vector Store: Chroma (local, persistent)")
    print("3. Retriever: similarity search with k=4")
