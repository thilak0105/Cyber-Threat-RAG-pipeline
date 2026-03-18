"""
Retrieval Router: Intelligently routes queries to appropriate retrievers.
"""

from typing import Dict, Any, List, Literal

RetrievalStrategy = Literal["GRAPH_ONLY", "VECTOR_ONLY", "HYBRID_PARALLEL", "HYBRID_FALLBACK"]


class RetrievalRouter:
    """
    Routes queries to appropriate retrieval strategies based on query analysis.
    
    Strategies:
    - GRAPH_ONLY: Use knowledge graph exclusively (entity-centric queries)
    - VECTOR_ONLY: Use vector search exclusively (conceptual queries)
    - HYBRID_PARALLEL: Use both and merge results (complex queries)
    - HYBRID_FALLBACK: Try graph first, fallback to vector if empty
    """
    
    def __init__(self):
        self.strategy_mapping = {
            "ENTITY_LOOKUP": "HYBRID_FALLBACK",
            "RELATIONSHIP": "HYBRID_PARALLEL",
            "CONCEPT": "VECTOR_ONLY",
            "FACT_CHECK": "GRAPH_ONLY"
        }
    
    def route(self, query_analysis: Dict[str, Any]) -> Dict[str, Any]:
        """
        Determine retrieval strategy based on query analysis.
        
        Args:
            query_analysis: Output from QueryAnalyzer.analyze()
        
        Returns:
            {
                "strategy": RetrievalStrategy,
                "graph_weight": 0.0-1.0,
                "vector_weight": 0.0-1.0,
                "reasoning": str
            }
        """
        
        query_type = query_analysis.get("query_type", "CONCEPT")
        scope = query_analysis.get("scope", "SINGLE_HOP")
        entities = query_analysis.get("entities", [])
        
        # Base strategy from query type
        strategy = self.strategy_mapping.get(query_type, "HYBRID_FALLBACK")
        
        # Adjust based on additional factors
        
        # If no entities mentioned, prefer vector search
        if len(entities) == 0 and query_type != "CONCEPT":
            strategy = "VECTOR_ONLY"
            reasoning = "No specific entities detected, using vector search"
        
        # If multi-hop and has entities, use parallel hybrid
        elif scope == "MULTI_HOP" and len(entities) > 0:
            strategy = "HYBRID_PARALLEL"
            reasoning = f"Multi-hop query with {len(entities)} entities, using parallel retrieval"
        
        # If single entity lookup, try graph first
        elif query_type == "ENTITY_LOOKUP" and len(entities) > 0:
            strategy = "HYBRID_FALLBACK"
            reasoning = f"Entity lookup for '{entities[0]}', trying graph first with vector fallback"
        
        # If relationship query with entities, definitely use graph
        elif query_type == "RELATIONSHIP" and len(entities) >= 2:
            strategy = "GRAPH_ONLY"
            reasoning = f"Relationship query between {len(entities)} entities, using graph"
        
        # Conceptual queries always use vector
        elif query_type == "CONCEPT":
            strategy = "VECTOR_ONLY"
            reasoning = "Conceptual query, using semantic vector search"
        
        # Fact-checking benefits from structured graph
        elif query_type == "FACT_CHECK":
            strategy = "GRAPH_ONLY"
            reasoning = "Fact-check query, using structured graph knowledge"
        
        else:
            reasoning = f"Default routing for {query_type} ({scope})"
        
        # Assign weights based on strategy
        weights = self._get_weights(strategy)
        
        return {
            "strategy": strategy,
            "graph_weight": weights["graph"],
            "vector_weight": weights["vector"],
            "reasoning": reasoning
        }
    
    def _get_weights(self, strategy: RetrievalStrategy) -> Dict[str, float]:
        """Return graph and vector weights for a given strategy."""
        
        weight_map = {
            "GRAPH_ONLY": {"graph": 1.0, "vector": 0.0},
            "VECTOR_ONLY": {"graph": 0.0, "vector": 1.0},
            "HYBRID_PARALLEL": {"graph": 0.6, "vector": 0.4},
            "HYBRID_FALLBACK": {"graph": 1.0, "vector": 0.5}  # Graph primary, vector secondary
        }
        
        return weight_map.get(strategy, {"graph": 0.5, "vector": 0.5})


if __name__ == "__main__":
    # Test the router
    router = RetrievalRouter()
    
    test_analyses = [
        {
            "query_type": "ENTITY_LOOKUP",
            "entities": ["Phishing"],
            "scope": "SINGLE_HOP",
            "keywords": ["phishing"],
            "reasoning": "Test"
        },
        {
            "query_type": "RELATIONSHIP",
            "entities": ["APT29", "PowerShell"],
            "scope": "MULTI_HOP",
            "keywords": ["tools", "use"],
            "reasoning": "Test"
        },
        {
            "query_type": "CONCEPT",
            "entities": [],
            "scope": "SINGLE_HOP",
            "keywords": ["lateral", "movement"],
            "reasoning": "Test"
        },
        {
            "query_type": "FACT_CHECK",
            "entities": ["Lazarus", "credential", "dumping"],
            "scope": "SINGLE_HOP",
            "keywords": ["does", "use"],
            "reasoning": "Test"
        }
    ]
    
    for i, analysis in enumerate(test_analyses, 1):
        print(f"\n=== Test {i}: {analysis['query_type']} ===")
        print(f"Entities: {analysis['entities']}")
        routing = router.route(analysis)
        print(f"Strategy: {routing['strategy']}")
        print(f"Weights: Graph={routing['graph_weight']}, Vector={routing['vector_weight']}")
        print(f"Reasoning: {routing['reasoning']}")
