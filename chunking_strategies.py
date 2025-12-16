"""
Text Chunking Strategies
Different approaches for splitting documents into chunks
"""

from typing import List
from langchain.schema import Document
from langchain.text_splitter import (
    RecursiveCharacterTextSplitter,
    CharacterTextSplitter,
    TokenTextSplitter,
)


class ChunkingStrategy:
    """Collection of text chunking strategies"""
    
    @staticmethod
    def recursive_split(
        documents: List[Document],
        chunk_size: int = 1000,
        chunk_overlap: int = 200
    ) -> List[Document]:
        """
        Recursive character splitting (RECOMMENDED for most use cases)
        Tries to split on paragraphs, then sentences, then words
        """
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""]
        )
        return splitter.split_documents(documents)
    
    @staticmethod
    def character_split(
        documents: List[Document],
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
        separator: str = "\n\n"
    ) -> List[Document]:
        """
        Simple character-based splitting
        Good for structured documents with clear separators
        """
        splitter = CharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separator=separator
        )
        return splitter.split_documents(documents)
    
    @staticmethod
    def token_split(
        documents: List[Document],
        chunk_size: int = 500,
        chunk_overlap: int = 50
    ) -> List[Document]:
        """
        Token-based splitting (good for LLM context management)
        Ensures chunks don't exceed token limits
        """
        splitter = TokenTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )
        return splitter.split_documents(documents)
    
    @staticmethod
    def semantic_split(
        documents: List[Document],
        buffer_size: int = 1,
        breakpoint_threshold_type: str = "percentile",
        breakpoint_threshold_amount: float = 95
    ) -> List[Document]:
        """
        Semantic chunking - splits based on meaning similarity
        Requires sentence-transformers (slower but more intelligent)
        """
        from langchain_experimental.text_splitter import SemanticChunker
        from langchain_openai import OpenAIEmbeddings
        
        # Note: Requires embeddings model
        embeddings = OpenAIEmbeddings()
        splitter = SemanticChunker(
            embeddings,
            buffer_size=buffer_size,
            breakpoint_threshold_type=breakpoint_threshold_type,
            breakpoint_threshold_amount=breakpoint_threshold_amount
        )
        return splitter.split_documents(documents)
    
    @staticmethod
    def custom_split(
        text: str,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
        separators: List[str] = None
    ) -> List[str]:
        """
        Custom splitting with specific separators
        Returns raw text chunks (not Document objects)
        """
        if separators is None:
            separators = ["\n\n", "\n", ". ", " "]
        
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=separators
        )
        return splitter.split_text(text)


# Recommended settings for different document types
CHUNK_CONFIGS = {
    "general": {"chunk_size": 1000, "chunk_overlap": 200},
    "code": {"chunk_size": 1500, "chunk_overlap": 300},
    "legal": {"chunk_size": 800, "chunk_overlap": 150},
    "chat": {"chunk_size": 500, "chunk_overlap": 50},
    "technical": {"chunk_size": 1200, "chunk_overlap": 200},
}


# Quick usage example
if __name__ == "__main__":
    from document_loader import DocumentLoader
    
    # Example workflow
    # 1. Load documents
    # docs = DocumentLoader.load_pdf("sample.pdf")
    
    # 2. Chunk with recommended strategy
    # chunks = ChunkingStrategy.recursive_split(docs, chunk_size=1000)
    
    # 3. Or use preset config
    # config = CHUNK_CONFIGS["general"]
    # chunks = ChunkingStrategy.recursive_split(docs, **config)
    
    print("ChunkingStrategy ready!")
    print(f"Available configs: {list(CHUNK_CONFIGS.keys())}")
