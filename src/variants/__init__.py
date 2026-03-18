"""
RAG System Variants for Comparison.

All variants follow the same interface:
    variant.generate(question: str) -> str
"""

from .baseline_rag import BaselineRAG
from .vector_only_rag import VectorOnlyRAG
from .graph_only_rag import GraphOnlyRAG
from .hybrid_parallel_rag import HybridParallelRAG

__all__ = ['BaselineRAG', 'VectorOnlyRAG', 'GraphOnlyRAG', 'HybridParallelRAG']
