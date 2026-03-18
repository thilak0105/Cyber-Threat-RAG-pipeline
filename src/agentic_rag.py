"""
Agentic RAG Orchestrator: Master system coordinating all components.
"""

from groq import Groq  # type: ignore
from typing import Dict, Any, Optional, List
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from agents.query_analyzer import QueryAnalyzer
from agents.retrieval_router import RetrievalRouter
from agents.validator import AnswerValidator
from neo4j_retriever import Neo4jRetriever
from vector_retriever import VectorRetriever


class AgenticRAG:
    """
    Agentic RAG System for Threat Intelligence.
    
    Pipeline:
    1. Query Analysis (classify query type, extract entities)
    2. Retrieval Routing (determine optimal retrieval strategy)
    3. Context Retrieval (execute strategy)
    4. Answer Generation (LLM synthesis)
    5. [Optional] Validation (self-correction)
    """
    
    def __init__(self, api_key: str, enable_validation: bool = False):
        self.api_key = api_key
        self.client = Groq(api_key=api_key)
        self.enable_validation = enable_validation
        
        # Initialize agents
        self.analyzer = QueryAnalyzer(api_key)
        self.router = RetrievalRouter()
        
        # Initialize validator if enabled
        if enable_validation:
            self.validator = AnswerValidator(api_key, confidence_threshold=3.5)
        else:
            self.validator = None
        
        # Initialize retrievers
        try:
            self.graph_retriever = Neo4jRetriever()
            self.graph_available = True
        except Exception as e:
            print(f"Warning: Neo4j unavailable ({e}), graph retrieval disabled")
            self.graph_retriever = None
            self.graph_available = False
        
        self.vector_retriever = VectorRetriever()
    
    def answer(self, question: str, verbose: bool = True) -> Dict[str, Any]:
        """
        Answer a question using the agentic RAG pipeline.
        
        Returns:
            {
                "question": str,
                "answer": str,
                "context_used": str,
                "retrieval_strategy": str,
                "query_analysis": dict,
                "routing_decision": dict,
                "metadata": dict
            }
        """
        
        if verbose:
            print(f"\n{'='*60}")
            print(f"QUESTION: {question}")
            print(f"{'='*60}\n")
        
        # Step 1: Query Analysis
        if verbose:
            print("→ Step 1: Analyzing query...")
        
        query_analysis = self.analyzer.analyze(question)
        
        if verbose:
            print(f"  Type: {query_analysis['query_type']}")
            print(f"  Entities: {query_analysis['entities']}")
            print(f"  Scope: {query_analysis['scope']}")
            print(f"  Reasoning: {query_analysis['reasoning']}\n")
        
        # Step 2: Retrieval Routing
        if verbose:
            print("→ Step 2: Determining retrieval strategy...")
        
        routing = self.router.route(query_analysis)
        
        if verbose:
            print(f"  Strategy: {routing['strategy']}")
            print(f"  Reasoning: {routing['reasoning']}\n")
        
        # Step 3: Context Retrieval
        if verbose:
            print("→ Step 3: Retrieving context...")
        
        context, retrieval_method = self._retrieve_context(
            question, 
            routing['strategy'],
            query_analysis
        )
        
        if verbose:
            print(f"  Method used: {retrieval_method}")
            print(f"  Context length: {len(context)} chars\n")
        
        # Step 4: Answer Generation
        if verbose:
            print("→ Step 4: Generating answer...\n")
        
        answer = self._generate_answer(question, context, query_analysis)
        
        # Step 5: Validation & Self-Correction (if enabled)
        validation_result = None
        if self.enable_validation and self.validator:
            validation_result = self.validator.validate_and_correct(
                question=question,
                answer=answer,
                context_used=context,
                retrieval_strategy=routing['strategy'],
                retrieval_func=self._retrieve_context,
                verbose=verbose
            )
            
            # Use corrected answer if validation improved it
            answer = validation_result['final_answer']
        
        # Prepare result
        result = {
            "question": question,
            "answer": answer,
            "context_used": context,
            "retrieval_strategy": routing['strategy'],
            "retrieval_method": retrieval_method,
            "query_analysis": query_analysis,
            "routing_decision": routing,
            "metadata": {
                "graph_available": self.graph_available,
                "context_length": len(context),
                "validation_enabled": self.enable_validation,
                "validation_result": validation_result
            }
        }
        
        if verbose:
            print(f"{'='*60}")
            print(f"ANSWER: {answer}")
            if validation_result:
                print(f"Confidence: {validation_result['confidence']:.2f}/5.0")
                if validation_result['was_corrected']:
                    print(f"✓ Self-corrected (orig: {validation_result['original_confidence']:.2f})")
            print(f"{'='*60}\n")
        
        return result
    
    def _retrieve_context(
        self, 
        question: str, 
        strategy: str,
        query_analysis: Dict[str, Any]
    ) -> tuple[str, str]:
        """
        Execute retrieval strategy and return context + method used.
        """
        
        # GRAPH_ONLY
        if strategy == "GRAPH_ONLY":
            if self.graph_available:
                facts = self.graph_retriever.get_facts_from_question(question)
                if facts:
                    context = self._format_graph_facts(facts)
                    return context, "graph"
            # Fallback to vector if graph unavailable
            docs = self.vector_retriever.search(question, top_k=5)
            context = self._format_vector_docs(docs)
            return context, "vector_fallback"
        
        # VECTOR_ONLY
        elif strategy == "VECTOR_ONLY":
            docs = self.vector_retriever.search(question, top_k=5)
            context = self._format_vector_docs(docs)
            return context, "vector"
        
        # HYBRID_FALLBACK
        elif strategy == "HYBRID_FALLBACK":
            # Try graph first
            if self.graph_available:
                facts = self.graph_retriever.get_facts_from_question(question)
                if facts and len(facts) >= 2:  # Require minimum facts
                    context = self._format_graph_facts(facts)
                    return context, "graph"
            
            # Fallback to vector
            docs = self.vector_retriever.search(question, top_k=5)
            context = self._format_vector_docs(docs)
            return context, "vector_fallback"
        
        # HYBRID_PARALLEL
        elif strategy == "HYBRID_PARALLEL":
            graph_context = ""
            vector_context = ""
            
            # Get graph facts
            if self.graph_available:
                facts = self.graph_retriever.get_facts_from_question(question)
                if facts:
                    graph_context = self._format_graph_facts(facts)
            
            # Get vector docs
            docs = self.vector_retriever.search(question, top_k=3)
            vector_context = self._format_vector_docs(docs)
            
            # Merge contexts
            if graph_context and vector_context:
                context = f"=== STRUCTURED KNOWLEDGE ===\n{graph_context}\n\n=== DOCUMENT EXCERPTS ===\n{vector_context}"
                return context, "hybrid"
            elif graph_context:
                return graph_context, "graph"
            else:
                return vector_context, "vector"
        
        # Default fallback
        docs = self.vector_retriever.search(question, top_k=5)
        context = self._format_vector_docs(docs)
        return context, "vector_default"
    
    def _format_graph_facts(self, facts: List[Dict]) -> str:
        """Format graph facts into readable context."""
        lines = []
        for fact in facts:
            line = f"• {fact['entity']} {fact['relation']} {fact['related_entity']}"
            if 'entity_type' in fact:
                line += f" [{fact['entity_type']}]"
            lines.append(line)
        return "\n".join(lines)
    
    def _format_vector_docs(self, docs: List[Dict]) -> str:
        """Format vector search results into readable context."""
        lines = []
        for i, doc in enumerate(docs, 1):
            source = doc.get('source_file', 'unknown')
            score = doc.get('score', 0.0)
            content = doc.get('content', '')
            lines.append(f"[{i}] {source} (relevance: {score:.2f})")
            lines.append(content)
            lines.append("")
        return "\n".join(lines)
    
    def _generate_answer(
        self, 
        question: str, 
        context: str,
        query_analysis: Dict[str, Any]
    ) -> str:
        """Generate answer using LLM with retrieved context."""
        
        query_type = query_analysis.get("query_type", "CONCEPT")
        
        # Customize prompt based on query type
        if query_type == "ENTITY_LOOKUP":
            instruction = "Provide a clear, concise description of the entity based on the context."
        elif query_type == "RELATIONSHIP":
            instruction = "Explain the relationships and connections between entities using the context."
        elif query_type == "CONCEPT":
            instruction = "Explain the concept comprehensively using the provided context."
        elif query_type == "FACT_CHECK":
            instruction = "Answer with a clear yes/no followed by supporting evidence from the context."
        else:
            instruction = "Answer the question accurately using the context."
        
        prompt = f"""You are a cybersecurity threat intelligence expert assistant.

{instruction}

IMPORTANT RULES:
1. Use ONLY information from the context below
2. Do NOT add external knowledge or assumptions
3. If the context is insufficient, acknowledge limitations
4. Cite specific facts from the context
5. Be precise and concise

Context:
{context}

Question: {question}

Answer:"""
        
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


def main():
    """Demo the agentic RAG system with and without validation."""
    
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set.")
    
    # Test queries covering different types
    test_queries = [
        "What tools are used in Phishing?",  # RELATIONSHIP
        "What is PowerShell?",  # ENTITY_LOOKUP
        "Explain lateral movement in cyberattacks",  # CONCEPT
        "Does APT29 use credential dumping?"  # FACT_CHECK
    ]
    
    print("\n" + "="*80)
    print("TESTING AGENTIC RAG WITH VALIDATION ENABLED")
    print("="*80)
    
    rag_with_validation = AgenticRAG(api_key, enable_validation=True)
    
    for query in test_queries:
        result = rag_with_validation.answer(query, verbose=True)
        print()  # Extra spacing between queries
    
    rag_with_validation.close()


if __name__ == "__main__":
    main()
