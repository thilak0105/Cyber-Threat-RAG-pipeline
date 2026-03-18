"""
Baseline RAG: Graph-first with vector fallback (current system).
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from groq import Groq  # type: ignore
from neo4j_retriever import Neo4jRetriever
from vector_retriever import VectorRetriever


class BaselineRAG:
    """
    Baseline RAG system: Try graph retrieval first, fallback to vector if empty.
    No intelligent routing or query analysis.
    """
    
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY is not set.")
        self.client = Groq(api_key=self.api_key)
        
        try:
            self.graph_retriever = Neo4jRetriever()
            self.graph_available = True
        except Exception as e:
            print(f"Warning: Neo4j unavailable, using vector-only")
            self.graph_retriever = None
            self.graph_available = False
        
        self.vector_retriever = VectorRetriever()
    
    def generate(self, question: str) -> str:
        """Generate answer using graph-first fallback strategy."""
        
        # Try graph first
        if self.graph_available:
            facts = self.graph_retriever.get_facts_from_question(question)
            if facts:
                context = "\n".join(
                    f"- {f['entity']} {f['relation']} {f['related_entity']}"
                    for f in facts
                )
                return self._generate_answer(question, context)
        
        # Fallback to vector
        docs = self.vector_retriever.search(question, top_k=5)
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
        """Clean up resources."""
        if self.graph_available and self.graph_retriever:
            self.graph_retriever.close()


if __name__ == "__main__":
    rag = BaselineRAG()
    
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
