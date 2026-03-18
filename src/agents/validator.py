"""
Answer Validator Agent: Assesses answer quality and triggers self-correction.
"""

from groq import Groq  # type: ignore
import re
from typing import Dict, Tuple, Callable


class AnswerValidator:
    """
    Validates answer quality and triggers self-correction if confidence is low.
    
    Features:
    - LLM-as-judge confidence scoring (1-5 scale)
    - Automatic retry with alternative retrieval strategy
    - Hallucination detection heuristics
    - Quality assessment metrics
    """
    
    def __init__(self, api_key: str, confidence_threshold: float = 3.0):
        self.client = Groq(api_key=api_key)
        self.model = "llama-3.1-8b-instant"
        self.confidence_threshold = confidence_threshold
    
    def validate_and_correct(
        self, 
        question: str, 
        answer: str,
        context_used: str,
        retrieval_strategy: str,
        retrieval_func: Callable,
        verbose: bool = False
    ) -> Dict:
        """
        Validate answer and attempt correction if confidence is low.
        
        Args:
            question: User question
            answer: Generated answer
            context_used: Context used for generation
            retrieval_strategy: Strategy used (for determining alternative)
            retrieval_func: Function to call for alternative retrieval
            verbose: Print validation steps
        
        Returns:
            {
                "final_answer": str,
                "confidence": float,
                "was_corrected": bool,
                "original_confidence": float,
                "validation_notes": str
            }
        """
        
        if verbose:
            print("→ Step 5: Validating answer...")
        
        # Step 1: Assess initial confidence
        original_confidence = self._assess_confidence(question, answer, context_used)
        
        if verbose:
            print(f"  Initial confidence: {original_confidence:.2f}/5.0")
        
        # Step 2: Check for quality issues
        quality_issues = self._detect_quality_issues(answer, context_used)
        
        if verbose and quality_issues:
            print(f"  Quality issues detected: {', '.join(quality_issues)}")
        
        # Step 3: Decide if correction is needed
        needs_correction = (
            original_confidence < self.confidence_threshold or 
            "hallucination" in quality_issues or
            "insufficient_context" in quality_issues
        )
        
        if not needs_correction:
            if verbose:
                print(f"  ✓ Answer validation passed")
            return {
                "final_answer": answer,
                "confidence": original_confidence,
                "was_corrected": False,
                "original_confidence": original_confidence,
                "validation_notes": "Answer meets quality threshold"
            }
        
        # Step 4: Attempt self-correction
        if verbose:
            print(f"  ⚠ Low confidence/quality issues detected, attempting correction...")
        
        # Choose alternative strategy
        alt_strategy = self._choose_alternative_strategy(retrieval_strategy)
        
        if verbose:
            print(f"  Trying alternative strategy: {alt_strategy}")
        
        try:
            # Retrieve with alternative strategy
            new_context, _ = retrieval_func(question, alt_strategy)
            
            # Regenerate answer
            new_answer = self._regenerate_answer(question, new_context)
            
            # Assess new confidence
            new_confidence = self._assess_confidence(question, new_answer, new_context)
            
            if verbose:
                print(f"  New confidence: {new_confidence:.2f}/5.0")
            
            # Decide whether to use corrected answer
            if new_confidence > original_confidence:
                if verbose:
                    print(f"  ✓ Correction improved quality (+{new_confidence - original_confidence:.2f})")
                
                return {
                    "final_answer": new_answer,
                    "confidence": new_confidence,
                    "was_corrected": True,
                    "original_confidence": original_confidence,
                    "validation_notes": f"Self-corrected using {alt_strategy} (improvement: +{new_confidence - original_confidence:.2f})"
                }
            else:
                if verbose:
                    print(f"  ✗ Correction did not improve quality, keeping original")
                
                return {
                    "final_answer": answer,
                    "confidence": original_confidence,
                    "was_corrected": False,
                    "original_confidence": original_confidence,
                    "validation_notes": f"Attempted correction with {alt_strategy} but did not improve"
                }
        
        except Exception as e:
            if verbose:
                print(f"  ✗ Correction failed: {e}")
            
            return {
                "final_answer": answer,
                "confidence": original_confidence,
                "was_corrected": False,
                "original_confidence": original_confidence,
                "validation_notes": f"Correction attempt failed: {str(e)}"
            }
    
    def _assess_confidence(self, question: str, answer: str, context: str) -> float:
        """
        Use LLM-as-judge to assess answer confidence (1-5 scale).
        """
        
        prompt = f"""You are an expert evaluator for a cybersecurity threat intelligence system.

Assess the quality and confidence of this answer on a 1-5 scale:

Question: {question}

Context Provided:
{context[:500]}...

Generated Answer:
{answer}

Scoring rubric:
1 = Wrong, completely made-up, or "I don't know"
2 = Vague, mostly incorrect, or very incomplete
3 = Partially correct but missing key information
4 = Mostly correct with minor issues or incompleteness  
5 = Accurate, complete, well-grounded in context

Consider:
- Is the answer grounded in the provided context?
- Does it directly address the question?
- Are there any obvious fabrications or hallucinations?
- Is it specific and actionable?

Respond with ONLY a number (1-5):
"""
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0
            )
            
            content = response.choices[0].message.content.strip()
            
            # Extract first number from response
            match = re.search(r'\b([1-5])\b', content)
            if match:
                return float(match.group(1))
            
            # Fallback: try direct float conversion
            return float(content)
            
        except Exception as e:
            print(f"Warning: Confidence assessment failed ({e}), defaulting to 3.0")
            return 3.0
    
    def _detect_quality_issues(self, answer: str, context: str) -> list[str]:
        """
        Detect quality issues using heuristics.
        
        Returns list of issue types detected:
        - "too_short": Answer is very brief
        - "hedging": Answer contains uncertainty markers
        - "insufficient_context": Context seems empty/weak
        - "hallucination": Answer contains info not in context
        """
        
        issues = []
        
        # Check answer length
        if len(answer) < 30:
            issues.append("too_short")
        
        # Check for hedging language
        hedging_phrases = [
            "i don't know", "i'm not sure", "unclear", 
            "cannot determine", "no information", "insufficient"
        ]
        if any(phrase in answer.lower() for phrase in hedging_phrases):
            issues.append("hedging")
        
        # Check context quality
        if len(context) < 50:
            issues.append("insufficient_context")
        
        # Simple hallucination heuristic: answer is much longer than context
        if len(answer) > len(context) * 0.7 and len(context) < 200:
            issues.append("possible_hallucination")
        
        return issues
    
    def _choose_alternative_strategy(self, current_strategy: str) -> str:
        """
        Choose an alternative retrieval strategy for self-correction.
        """
        
        # Strategy alternatives mapping
        alternatives = {
            "GRAPH_ONLY": "HYBRID_PARALLEL",
            "VECTOR_ONLY": "HYBRID_PARALLEL",
            "HYBRID_FALLBACK": "VECTOR_ONLY",  # If graph didn't help, try pure vector
            "HYBRID_PARALLEL": "VECTOR_ONLY",  # If hybrid failed, simplify to vector
            "graph": "HYBRID_PARALLEL",
            "vector": "HYBRID_PARALLEL",
            "hybrid": "VECTOR_ONLY"
        }
        
        return alternatives.get(current_strategy, "HYBRID_PARALLEL")
    
    def _regenerate_answer(self, question: str, context: str) -> str:
        """
        Regenerate answer from new context.
        """
        
        prompt = f"""You are a cybersecurity threat intelligence expert assistant.

Answer the question using ONLY the context below.

IMPORTANT RULES:
1. Use ONLY information from the context
2. Do NOT add external knowledge
3. If context is insufficient, acknowledge limitations clearly
4. Be precise and cite specific facts from context

Context:
{context}

Question: {question}

Answer:"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )
        
        return response.choices[0].message.content.strip()


if __name__ == "__main__":
    # Test the validator
    import os
    
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set.")
    validator = AnswerValidator(api_key, confidence_threshold=3.5)
    
    # Test case 1: Good answer
    print("=== Test 1: Good Answer ===")
    test_context = "APT29 uses tools including Mimikatz for credential dumping, PowerShell for execution, and Cobalt Strike for command and control."
    test_answer = "APT29 uses Mimikatz, PowerShell, and Cobalt Strike."
    test_question = "What tools does APT29 use?"
    
    confidence = validator._assess_confidence(test_question, test_answer, test_context)
    print(f"Confidence: {confidence:.2f}/5.0")
    
    issues = validator._detect_quality_issues(test_answer, test_context)
    print(f"Issues: {issues if issues else 'None'}")
    
    # Test case 2: Poor answer
    print("\n=== Test 2: Poor Answer ===")
    poor_answer = "I don't know."
    poor_context = ""
    
    confidence = validator._assess_confidence(test_question, poor_answer, poor_context)
    print(f"Confidence: {confidence:.2f}/5.0")
    
    issues = validator._detect_quality_issues(poor_answer, poor_context)
    print(f"Issues: {issues}")
