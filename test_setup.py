#!/usr/bin/env python3
"""
Quick Setup Test Script
Run this to verify your RAG templates are ready to use
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    print("🔍 Testing imports...")
    
    try:
        from document_loader import DocumentLoader
        print("  ✅ document_loader")
    except ImportError as e:
        print(f"  ❌ document_loader: {e}")
        return False
    
    try:
        from chunking_strategies import ChunkingStrategy, CHUNK_CONFIGS
        print("  ✅ chunking_strategies")
    except ImportError as e:
        print(f"  ❌ chunking_strategies: {e}")
        return False
    
    try:
        from vector_store_setup import VectorStoreManager, EmbeddingsManager
        print("  ✅ vector_store_setup")
    except ImportError as e:
        print(f"  ❌ vector_store_setup: {e}")
        return False
    
    try:
        from retrieval_chain import RAGChainBuilder
        print("  ✅ retrieval_chain")
    except ImportError as e:
        print(f"  ❌ retrieval_chain: {e}")
        return False
    
    return True


def test_dependencies():
    """Test if required packages are installed"""
    print("\n🔍 Testing dependencies...")
    
    packages = [
        ("langchain", "LangChain"),
        ("openai", "OpenAI"),
        ("chromadb", "ChromaDB"),
        ("gradio", "Gradio"),
        ("pypdf", "PyPDF"),
        ("tiktoken", "Tiktoken"),
    ]
    
    all_installed = True
    for package, name in packages:
        try:
            __import__(package)
            print(f"  ✅ {name}")
        except ImportError:
            print(f"  ❌ {name} (run: pip install {package})")
            all_installed = False
    
    return all_installed


def test_api_keys():
    """Check if API keys are set"""
    print("\n🔍 Checking API keys...")
    
    keys = {
        "OPENAI_API_KEY": "OpenAI",
        "ANTHROPIC_API_KEY": "Anthropic (optional)",
    }
    
    found_keys = []
    for key, name in keys.items():
        if os.getenv(key):
            print(f"  ✅ {name}")
            found_keys.append(key)
        else:
            print(f"  ⚠️  {name} not found")
    
    if "OPENAI_API_KEY" not in found_keys:
        print("\n  ⚠️  Warning: You need at least OPENAI_API_KEY to run the app")
        print("  Set it in .env file or environment variables")
    
    return len(found_keys) > 0


def test_basic_functionality():
    """Test basic RAG functionality"""
    print("\n🔍 Testing basic functionality...")
    
    try:
        from chunking_strategies import ChunkingStrategy
        from langchain.schema import Document
        
        # Create a test document
        test_doc = Document(
            page_content="This is a test document for RAG system validation.",
            metadata={"source": "test"}
        )
        
        # Test chunking
        chunks = ChunkingStrategy.recursive_split([test_doc], chunk_size=50)
        
        if len(chunks) > 0:
            print(f"  ✅ Chunking works! Created {len(chunks)} chunks")
            return True
        else:
            print("  ❌ Chunking failed - no chunks created")
            return False
            
    except Exception as e:
        print(f"  ❌ Functionality test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("🚀 RAG Assessment Templates - Setup Validator")
    print("=" * 60)
    
    results = []
    
    # Run tests
    results.append(("Imports", test_imports()))
    results.append(("Dependencies", test_dependencies()))
    results.append(("API Keys", test_api_keys()))
    results.append(("Functionality", test_basic_functionality()))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Summary")
    print("=" * 60)
    
    all_passed = True
    for test_name, passed in results:
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name:20s}: {status}")
        if not passed:
            all_passed = False
    
    print("=" * 60)
    
    if all_passed:
        print("\n🎉 All tests passed! You're ready to go!")
        print("\nNext steps:")
        print("1. Run: python app.py")
        print("2. Open: http://localhost:7860")
        print("3. Start building your RAG system!")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")
        print("\nCommon fixes:")
        print("- Run: pip install -r requirements.txt")
        print("- Set API keys in .env file")
        print("- Check Python version (3.8+ required)")
        return 1


if __name__ == "__main__":
    sys.exit(main())
