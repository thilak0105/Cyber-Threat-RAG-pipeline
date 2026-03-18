"""
Vector-Only RAG: Pure semantic search, no graph retrieval.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from groq import Groq  # type: ignore
from vector_retriever import VectorRetriever


class VectorOnlyRAG:
    """
    Vector-only RAG system: Uses only semantic vector search.
    Good for: Conceptual queries, general knowledge questions.
    """
    
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY is not set.")
        self.client = Groq(api_key=self.api_key)
        self.vector_retriever = VectorRetriever()
    
    def generate(self, question: str) -> str:
        """Generate answer using vector retrieval only."""
        
        # Retrieve from vector store
        docs = self.vector_retriever.search(question, top_k=5)
        
        # Format context
        context = "\n\n".join(
            f"[{doc['source_file']} | score={doc['score']:.3f}]\n{doc['content']}"
            for doc in docs
        )
        
        return self._generate_answer(question, context)
    
    def _generate_answer(self, question: str, context: str) -> str:
        """Generate answer using LLM."""
        
        prompt = f"""You are a cybersecurity threat intelligence assistant.

Answer the question using ONLY the context below.
Do NOT add any information that is not present.

Context:
{context}

Question: {question}

Answer:
"""
        
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )
        
        return response.choices[0].message.content.strip()
    
    def close(self):
        """Clean up resources (none needed for vector-only)."""
        pass


if __name__ == "__main__":
    rag = VectorOnlyRAG()
    
    test_questions = [
        "What tools are used in Phishing?",
        "What is PowerShell?",
        "How does lateral movement work?"
    ]
    
    for question in test_questions:
        print(f"\nQ: {question}")
        answer = rag.generate(question)
        print(f"A: {answer[:200]}...")
    
    rag.close()
