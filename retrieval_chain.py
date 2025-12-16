"""
RAG Retrieval Chain Module
Different RAG chain implementations
"""

from typing import Optional, List, Dict
from langchain.schema import Document
from langchain.chains import RetrievalQA, ConversationalRetrievalChain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains.retrieval import create_retrieval_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.memory import ConversationBufferMemory


class RAGChainBuilder:
    """Build different types of RAG chains"""
    
    @staticmethod
    def create_basic_qa_chain(
        llm,
        retriever,
        chain_type: str = "stuff",
        return_source_documents: bool = True
    ):
        """
        Basic QA chain (simple, fast)
        Good for: Simple Q&A without conversation history
        
        chain_type options:
        - "stuff": All docs in one prompt (fastest, limited by context)
        - "map_reduce": Summarize each doc, then combine
        - "refine": Iteratively refine answer with each doc
        """
        return RetrievalQA.from_chain_type(
            llm=llm,
            chain_type=chain_type,
            retriever=retriever,
            return_source_documents=return_source_documents
        )
    
    @staticmethod
    def create_conversational_chain(
        llm,
        retriever,
        memory: Optional[ConversationBufferMemory] = None,
        return_source_documents: bool = True
    ):
        """
        Conversational RAG chain (maintains chat history)
        Good for: Multi-turn conversations, follow-up questions
        """
        if memory is None:
            memory = ConversationBufferMemory(
                memory_key="chat_history",
                return_messages=True,
                output_key="answer"
            )
        
        return ConversationalRetrievalChain.from_llm(
            llm=llm,
            retriever=retriever,
            memory=memory,
            return_source_documents=return_source_documents,
            verbose=False
        )
    
    @staticmethod
    def create_custom_chain_with_prompt(
        llm,
        retriever,
        system_prompt: Optional[str] = None
    ):
        """
        Custom RAG chain with custom prompt
        Good for: Specific use cases needing custom instructions
        """
        if system_prompt is None:
            system_prompt = """You are an assistant for question-answering tasks. 
Use the following pieces of retrieved context to answer the question. 
If you don't know the answer, just say that you don't know. 
Use three sentences maximum and keep the answer concise.

Context: {context}

Question: {input}"""
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "{input}")
        ])
        
        # Create document chain
        document_chain = create_stuff_documents_chain(llm, prompt)
        
        # Create retrieval chain
        retrieval_chain = create_retrieval_chain(retriever, document_chain)
        
        return retrieval_chain
    
    @staticmethod
    def create_chain_with_citations(
        llm,
        retriever,
        include_metadata: bool = True
    ):
        """
        RAG chain that includes source citations
        Good for: Academic/legal use cases needing source tracking
        """
        system_prompt = """You are an assistant for question-answering tasks.
Use the following pieces of retrieved context to answer the question.
Always cite your sources by mentioning the document name or page number.
If you don't know the answer, say so clearly.

Context: {context}

Question: {input}"""
        
        return RAGChainBuilder.create_custom_chain_with_prompt(
            llm=llm,
            retriever=retriever,
            system_prompt=system_prompt
        )


# Prompt Templates Library
class PromptTemplates:
    """Collection of useful prompt templates"""
    
    GENERAL_QA = """You are a helpful assistant. Use the following context to answer the question.
    
Context: {context}

Question: {input}

Answer:"""
    
    CONCISE = """You are a concise assistant. Answer in 2-3 sentences maximum using the context below.
    
Context: {context}

Question: {input}

Answer:"""
    
    DETAILED = """You are a detailed assistant. Provide a comprehensive answer using the context below.
Include relevant details and examples.
    
Context: {context}

Question: {input}

Answer:"""
    
    WITH_SOURCES = """You are an assistant that always cites sources. Use the context to answer and cite specific sources.
    
Context: {context}

Question: {input}

Answer (with citations):"""
    
    CHAT_ASSISTANT = """You are a friendly AI assistant helping users understand documents.
Use the context to answer, but maintain a conversational tone.
    
Context: {context}

Question: {input}

Answer:"""
    
    TECHNICAL = """You are a technical expert. Provide precise, technical answers using the context.
Use proper terminology and be accurate.
    
Context: {context}

Question: {input}

Answer:"""


def format_docs(docs: List[Document]) -> str:
    """Format retrieved documents into a string"""
    return "\n\n".join([doc.page_content for doc in docs])


def extract_sources(response: Dict) -> List[str]:
    """Extract source documents from chain response"""
    if "source_documents" in response:
        sources = []
        for doc in response["source_documents"]:
            source = doc.metadata.get("source", "Unknown")
            page = doc.metadata.get("page", "")
            if page:
                sources.append(f"{source} (page {page})")
            else:
                sources.append(source)
        return list(set(sources))  # Remove duplicates
    return []


# Quick usage example
if __name__ == "__main__":
    print("RAGChainBuilder ready!")
    print("\nAvailable chain types:")
    print("1. Basic QA Chain - Simple Q&A")
    print("2. Conversational Chain - Multi-turn chat")
    print("3. Custom Prompt Chain - Flexible prompting")
    print("4. Citation Chain - Source tracking")
    print(f"\nAvailable prompt templates: {len([attr for attr in dir(PromptTemplates) if not attr.startswith('_')])}")
