"""
Document Loader Module
Supports: PDF, TXT, DOCX, CSV, Web scraping
"""

from typing import List
import os
from pathlib import Path

# LangChain document loaders
from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    CSVLoader,
    Docx2txtLoader,
    WebBaseLoader
)
from langchain.schema import Document


class DocumentLoader:
    """Universal document loader that auto-detects file types"""
    
    @staticmethod
    def load_pdf(file_path: str) -> List[Document]:
        """Load PDF documents"""
        loader = PyPDFLoader(file_path)
        return loader.load()
    
    @staticmethod
    def load_txt(file_path: str) -> List[Document]:
        """Load text files"""
        loader = TextLoader(file_path, encoding='utf-8')
        return loader.load()
    
    @staticmethod
    def load_docx(file_path: str) -> List[Document]:
        """Load Word documents"""
        loader = Docx2txtLoader(file_path)
        return loader.load()
    
    @staticmethod
    def load_csv(file_path: str) -> List[Document]:
        """Load CSV files"""
        loader = CSVLoader(file_path)
        return loader.load()
    
    @staticmethod
    def load_from_url(url: str) -> List[Document]:
        """Load content from web URL"""
        loader = WebBaseLoader(url)
        return loader.load()
    
    @staticmethod
    def load_from_urls(urls: List[str]) -> List[Document]:
        """Load content from multiple URLs"""
        loader = WebBaseLoader(urls)
        return loader.load()
    
    @staticmethod
    def load_auto(file_path: str) -> List[Document]:
        """Auto-detect file type and load accordingly"""
        suffix = Path(file_path).suffix.lower()
        
        loaders = {
            '.pdf': DocumentLoader.load_pdf,
            '.txt': DocumentLoader.load_txt,
            '.docx': DocumentLoader.load_docx,
            '.csv': DocumentLoader.load_csv,
        }
        
        loader_func = loaders.get(suffix)
        if loader_func:
            return loader_func(file_path)
        else:
            raise ValueError(f"Unsupported file type: {suffix}")
    
    @staticmethod
    def load_directory(directory: str, glob_pattern: str = "**/*") -> List[Document]:
        """Load all documents from a directory"""
        from langchain_community.document_loaders import DirectoryLoader
        
        loader = DirectoryLoader(
            directory,
            glob=glob_pattern,
            show_progress=True
        )
        return loader.load()


# Quick usage example
if __name__ == "__main__":
    # Example usage
    loader = DocumentLoader()
    
    # Load single file
    # docs = loader.load_pdf("sample.pdf")
    
    # Load from URL
    # docs = loader.load_from_url("https://example.com/article")
    
    # Load directory
    # docs = loader.load_directory("./data", glob_pattern="**/*.pdf")
    
    print("DocumentLoader ready!")
