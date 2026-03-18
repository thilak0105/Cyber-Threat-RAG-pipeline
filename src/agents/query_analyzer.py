"""
Query Analyzer Agent: Classifies query type and extracts key entities/concepts.
"""

from groq import Groq  # type: ignore
import json
import re
from typing import Dict, List, Any


class QueryAnalyzer:
    """
    Analyzes user queries to determine:
    - Query type (ENTITY_LOOKUP, RELATIONSHIP, CONCEPT, FACT_CHECK)
    - Extracted entities
    - Query scope (SINGLE_HOP, MULTI_HOP)
    - Suggested retrieval strategy
    """
    
    def __init__(self, api_key: str):
        self.client = Groq(api_key=api_key)
        self.model = "llama-3.1-8b-instant"
    
    def analyze(self, question: str) -> Dict[str, Any]:
        """
        Analyze the query and return structured analysis.
        
        Returns:
            {
                "query_type": "ENTITY_LOOKUP" | "RELATIONSHIP" | "CONCEPT" | "FACT_CHECK",
                "entities": ["entity1", "entity2"],
                "scope": "SINGLE_HOP" | "MULTI_HOP",
                "keywords": ["keyword1", "keyword2"],
                "reasoning": "explanation of classification"
            }
        """
        
        prompt = f"""You are a query analysis agent for a cybersecurity threat intelligence system.

Analyze the following question and classify it into one of these types:

1. **ENTITY_LOOKUP**: Direct questions about a specific entity (tool, malware, TTP, threat actor)
   Example: "What is Phishing?", "Describe PowerShell"

2. **RELATIONSHIP**: Questions about connections between entities
   Example: "What tools are used in Phishing?", "How does Lazarus use PowerShell?"

3. **CONCEPT**: Broad conceptual questions requiring general knowledge
   Example: "What is lateral movement?", "Explain credential dumping techniques"

4. **FACT_CHECK**: Verification or yes/no questions
   Example: "Does APT29 use PowerShell?", "Is Phishing part of Initial Access?"

Also determine:
- **scope**: "SINGLE_HOP" (answer requires 1-2 graph hops) or "MULTI_HOP" (complex, multi-step reasoning)
- **entities**: List specific entities mentioned (malware names, tools, TTPs, threat actors)
- **keywords**: Key technical terms for semantic search

Question: "{question}"

Respond with ONLY a valid JSON object:
{{
    "query_type": "<type>",
    "entities": ["entity1", "entity2"],
    "scope": "<scope>",
    "keywords": ["keyword1", "keyword2"],
    "reasoning": "<brief explanation>"
}}
"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0
            )
            
            content = response.choices[0].message.content.strip()
            
            # Extract JSON from response (handle fenced blocks)
            json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', content, re.DOTALL)
            if json_match:
                content = json_match.group(1)
            
            analysis = json.loads(content)
            
            # Validate required fields
            required = ["query_type", "entities", "scope", "keywords", "reasoning"]
            for field in required:
                if field not in analysis:
                    raise ValueError(f"Missing required field: {field}")
            
            # Normalize query_type
            valid_types = ["ENTITY_LOOKUP", "RELATIONSHIP", "CONCEPT", "FACT_CHECK"]
            if analysis["query_type"] not in valid_types:
                # Default to CONCEPT for unknown types
                analysis["query_type"] = "CONCEPT"
            
            return analysis
            
        except Exception as e:
            # Fallback: simple heuristic-based classification
            print(f"Warning: LLM analysis failed ({e}), using heuristics")
            return self._heuristic_analysis(question)
    
    def _heuristic_analysis(self, question: str) -> Dict[str, Any]:
        """Fallback rule-based analysis if LLM fails."""
        
        question_lower = question.lower()
        
        # Simple keyword-based classification
        query_type = "CONCEPT"
        scope = "SINGLE_HOP"
        
        if any(word in question_lower for word in ["what is", "describe", "define"]):
            query_type = "ENTITY_LOOKUP"
        elif any(word in question_lower for word in ["how does", "what tools", "what techniques", "which"]):
            query_type = "RELATIONSHIP"
            scope = "MULTI_HOP"
        elif any(word in question_lower for word in ["does", "is", "can", "are"]):
            query_type = "FACT_CHECK"
        
        # Extract potential entities (capitalized words)
        entities = re.findall(r'\b[A-Z][a-zA-Z0-9_-]+\b', question)
        
        # Extract keywords (remove common words)
        stop_words = {"the", "a", "an", "is", "are", "what", "how", "does", "in", "for", "of"}
        keywords = [w for w in question_lower.split() if w not in stop_words and len(w) > 3]
        
        return {
            "query_type": query_type,
            "entities": entities[:3],  # Limit to top 3
            "scope": scope,
            "keywords": keywords[:5],  # Limit to top 5
            "reasoning": "Heuristic-based classification (LLM unavailable)"
        }


if __name__ == "__main__":
    # Test the analyzer
    import os
    
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set.")
    analyzer = QueryAnalyzer(api_key)
    
    test_queries = [
        "What tools are used in Phishing?",
        "What is PowerShell?",
        "Explain lateral movement techniques",
        "Does APT29 use credential dumping?"
    ]
    
    for query in test_queries:
        print(f"\nQuery: {query}")
        analysis = analyzer.analyze(query)
        print(f"Type: {analysis['query_type']}")
        print(f"Entities: {analysis['entities']}")
        print(f"Scope: {analysis['scope']}")
        print(f"Reasoning: {analysis['reasoning']}")
