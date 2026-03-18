"""
Graph-Only RAG: Pure knowledge graph retrieval, no vector fallback.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from groq import Groq  # type: ignore
from neo4j_retriever import Neo4jRetriever


class GraphOnlyRAG:
    """
    Graph-only RAG system: Uses only knowledge graph retrieval.
    Good for: Entity-centric queries, relationship questions, fact-checking.
    Limitation: May return empty results for broad conceptual queries.
    """
    
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        if not self.api_key:
            raise ValueError("GROQ_API_KEY is not set.")
        self.client = Groq(api_key=self.api_key)
        self.graph_retriever = Neo4jRetriever()
    
    def generate(self, question: str) -> str:
        """Generate answer using graph retrieval only."""
        
        # Retrieve from graph
        facts = self.graph_retriever.get_facts_from_question(question)
        
        if not facts:
            return "I don't have sufficient information in the knowledge graph to answer this question."
        
        # Format context from graph facts
        context = "\n".join(
            f"- {f['entity']} {f['relation']} {f['related_entity']}"
            for f in facts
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
        self.graph_retriever.close()


if __name__ == "__main__":
    rag = GraphOnlyRAG()
    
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
