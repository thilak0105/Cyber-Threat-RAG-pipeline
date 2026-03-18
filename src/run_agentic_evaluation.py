"""
Evaluate Agentic RAG against Baseline.

Compares 6 variants:
1. Baseline (graph-first fallback, no agents)
2. Vector-Only (pure semantic search)
3. Graph-Only (pure graph, no fallback)
4. Hybrid-Parallel (always uses both)
5. Agentic (intelligent routing)
6. Agentic+Validator (full system with self-correction)
"""

import json
import time
import sys
import os
from typing import Dict, List

# Import evaluation components
from evaluator import RAGEvaluator
from neo4j_retriever import Neo4jRetriever
from vector_retriever import VectorRetriever
from rag_generator import generate_answer
from agentic_rag import AgenticRAG
from variants.baseline_rag import BaselineRAG
from variants.vector_only_rag import VectorOnlyRAG
from variants.graph_only_rag import GraphOnlyRAG
from variants.hybrid_parallel_rag import HybridParallelRAG

# Initialize evaluator
evaluator = RAGEvaluator(use_llm_judge=False)

# Rate limiting configuration
RATE_LIMIT_DELAY = 2.0  # seconds between API calls to avoid 429 errors


def compute_metrics(answer: str, question_data: Dict) -> Dict:
    """Compute evaluation metrics for an answer."""
    
    expected_entities = question_data.get('expected_entities', [])
    reference_answer = question_data.get('reference_answer', '')
    
    # Entity recall
    entity_recall = evaluator.compute_entity_recall(answer, expected_entities)
    
    # Lexical similarity
    lexical_sim = evaluator.lexical_similarity(answer, reference_answer)
    
    # Check for hedging
    hedging_phrases = ["may", "might", "could", "possibly", "unclear", "uncertain"]
    has_hedging = any(phrase in answer.lower() for phrase in hedging_phrases)
    
    return {
        "entity_recall": entity_recall,
        "lexical_similarity": lexical_sim,
        "has_hedging": has_hedging,
        "answer_length": len(answer)
    }


def evaluate_variant(variant_name: str, variant_class, question: str, question_data: Dict) -> Dict:
    """Evaluate a RAG variant."""
    
    rag = variant_class()
    
    start_time = time.time()
    answer = rag.generate(question)
    latency = time.time() - start_time
    
    rag.close()
    time.sleep(RATE_LIMIT_DELAY)  # Rate limiting
    
    return {
        "answer": answer,
        "retrieval_method": variant_name,
        "latency": latency,
        "context_length": len(answer)
    }


def evaluate_agentic(question: str, question_data: Dict, enable_validation: bool = False) -> Dict:
    """Evaluate agentic RAG (with optional validation)."""
    
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise ValueError("GROQ_API_KEY is not set.")
    rag = AgenticRAG(api_key, enable_validation=enable_validation)
    
    start_time = time.time()
    result = rag.answer(question, verbose=False)
    latency = time.time() - start_time
    
    rag.close()
    time.sleep(RATE_LIMIT_DELAY)  # Rate limiting
    
    # Extract validation info if present
    validation_info = result['metadata'].get('validation_result')
    
    return {
        "answer": result['answer'],
        "retrieval_method": result['retrieval_method'],
        "retrieval_strategy": result['retrieval_strategy'],
        "latency": latency,
        "context_length": result['metadata']['context_length'],
        "query_type": result['query_analysis']['query_type'],
        "was_validated": enable_validation,
        "was_corrected": validation_info['was_corrected'] if validation_info else False,
        "confidence": validation_info['confidence'] if validation_info else None
    }


def run_comparison_evaluation():
    """Run full comparison evaluation."""
    
    # Load test questions
    test_file = "../data/evaluation/test_questions.json"
    with open(test_file, 'r') as f:
        test_questions = json.load(f)
    
    print(f"\n{'='*80}")
    print(f"RAG VARIANT COMPARISON EVALUATION")
    print(f"{'='*80}\n")
    print(f"Test questions: {len(test_questions)}")
    print(f"Variants: Baseline, Vector-Only, Graph-Only, Hybrid-Parallel, Agentic, Agentic+Validator")
    print(f"Rate limit delay: {RATE_LIMIT_DELAY}s between calls\n")
    
    all_results = []
    
    # Define variants to test
    variants = [
        ("baseline", BaselineRAG),
        ("vector_only", VectorOnlyRAG),
        ("graph_only", GraphOnlyRAG),
        ("hybrid_parallel", HybridParallelRAG),
    ]
    
    for q_data in test_questions:
        question = q_data['question']
        q_id = q_data['id']
        
        print(f"\n[Q{q_id:02d}] {question}")
        
        # Evaluate standard variants
        for variant_name, variant_class in variants:
            print(f"  → {variant_name}...", end=" ", flush=True)
            try:
                result = evaluate_variant(variant_name, variant_class, question, q_data)
                metrics = compute_metrics(result['answer'], q_data)
                
                all_results.append({
                    "variant": variant_name,
                    "question_id": q_id,
                    "category": q_data.get('category', 'unknown'),
                    **result,
                    **metrics
                })
                
                print(f"✓ ({result['latency']:.2f}s)")
            except Exception as e:
                print(f"✗ Error: {e}")
        
        # Evaluate Agentic (no validation)
        print(f"  → agentic...", end=" ", flush=True)
        try:
            agentic_result = evaluate_agentic(question, q_data, enable_validation=False)
            agentic_metrics = compute_metrics(agentic_result['answer'], q_data)
            
            all_results.append({
                "variant": "agentic",
                "question_id": q_id,
                "category": q_data.get('category', 'unknown'),
                **agentic_result,
                **agentic_metrics
            })
            
            print(f"✓ ({agentic_result['retrieval_method']}, {agentic_result['latency']:.2f}s)")
        except Exception as e:
            print(f"✗ Error: {e}")
        
        # Evaluate Agentic+Validator
        print(f"  → agentic_validated...", end=" ", flush=True)
        try:
            validated_result = evaluate_agentic(question, q_data, enable_validation=True)
            validated_metrics = compute_metrics(validated_result['answer'], q_data)
            
            all_results.append({
                "variant": "agentic_validated",
                "question_id": q_id,
                "category": q_data.get('category', 'unknown'),
                **validated_result,
                **validated_metrics
            })
            
            corrected_flag = " [CORRECTED]" if validated_result['was_corrected'] else ""
            print(f"✓ ({validated_result['retrieval_method']}, {validated_result['latency']:.2f}s){corrected_flag}")
        except Exception as e:
            print(f"✗ Error: {e}")
    
    # Save detailed results
    results_file = "../results/variant_comparison.json"
    os.makedirs("../results", exist_ok=True)
    with open(results_file, 'w') as f:
        json.dump(all_results, indent=2, fp=f)
    
    print(f"\n✓ Detailed results saved to: {results_file}")
    
    # Generate summary
    generate_summary(all_results)


def generate_summary(results: List[Dict]):
    """Generate comparison summary report."""
    
    print(f"\n{'='*80}")
    print("COMPARISON SUMMARY")
    print(f"{'='*80}\n")
    
    variants = ["baseline", "vector_only", "graph_only", "hybrid_parallel", "agentic", "agentic_validated"]
    
    summary = {}
    
    for variant in variants:
        variant_results = [r for r in results if r['variant'] == variant]
        
        if not variant_results:
            continue
        
        # Compute averages
        avg_entity_recall = sum(r['entity_recall'] for r in variant_results) / len(variant_results)
        avg_lexical_sim = sum(r['lexical_similarity'] for r in variant_results) / len(variant_results)
        avg_latency = sum(r['latency'] for r in variant_results) / len(variant_results)
        avg_answer_length = sum(r['answer_length'] for r in variant_results) / len(variant_results)
        
        # Count hedging
        hedging_count = sum(1 for r in variant_results if r['has_hedging'])
        hedging_rate = hedging_count / len(variant_results)
        
        # Count corrections (only for validated)
        corrections = sum(1 for r in variant_results if r.get('was_corrected', False))
        
        summary[variant] = {
            "entity_recall": avg_entity_recall,
            "lexical_similarity": avg_lexical_sim,
            "latency": avg_latency,
            "answer_length": avg_answer_length,
            "hedging_rate": hedging_rate,
            "corrections": corrections,
            "total_questions": len(variant_results)
        }
    
    # Print comparison table
    print(f"{'Metric':<25} {'Baseline':>12} {'Vector':>12} {'Graph':>12} {'Hybrid':>12} {'Agentic':>12} {'+ Valid':>12}")
    print("-" * 100)
    
    metrics = [
        ("Entity Recall", "entity_recall", "{:.3f}"),
        ("Lexical Similarity", "lexical_similarity", "{:.3f}"),
        ("Avg Latency (s)", "latency", "{:.2f}"),
        ("Answer Length (chars)", "answer_length", "{:.0f}"),
        ("Hedging Rate (%)", "hedging_rate", "{:.1f}"),
    ]
    
    for label, key, fmt in metrics:
        values = []
        for var in ["baseline", "vector_only", "graph_only", "hybrid_parallel", "agentic", "agentic_validated"]:
            val = summary.get(var, {}).get(key, 0)
            # Convert percentages
            if "Rate" in label:
                val *= 100
            values.append(fmt.format(val))
        
        print(f"{label:<25} {values[0]:>12} {values[1]:>12} {values[2]:>12} {values[3]:>12} {values[4]:>12} {values[5]:>12}")
    
    # Self-corrections row
    corrections = [summary.get(v, {}).get("corrections", 0) for v in ["baseline", "vector_only", "graph_only", "hybrid_parallel", "agentic", "agentic_validated"]]
    print(f"{'Self-Corrections':<25} {corrections[0]:>12} {corrections[1]:>12} {corrections[2]:>12} {corrections[3]:>12} {corrections[4]:>12} {corrections[5]:>12}")
    
    # Save summary
    summary_file = "../results/variant_comparison_summary.json"
    with open(summary_file, 'w') as f:
        json.dump(summary, indent=2, fp=f)
    
    print(f"\n✓ Summary saved to: {summary_file}")
    
    # Key findings
    print(f"\n{'='*80}")
    print("KEY FINDINGS")
    print(f"{'='*80}\n")
    
    if "baseline" in summary and "agentic" in summary:
        entity_improvement = ((summary["agentic"]["entity_recall"] - summary["baseline"]["entity_recall"]) 
                             / summary["baseline"]["entity_recall"] * 100)
        latency_diff = summary["agentic"]["latency"] - summary["baseline"]["latency"]
        
        print(f"1. Agentic RAG improves entity recall by {entity_improvement:+.1f}% over baseline")
        print(f"2. Agentic RAG adds {latency_diff:+.2f}s latency")
        print(f"3. Agentic reduces hedging from {summary['baseline']['hedging_rate']*100:.1f}% to {summary['agentic']['hedging_rate']*100:.1f}%")
    
    if "agentic_validated" in summary:
        corrections = summary["agentic_validated"]["corrections"]
        total = summary["agentic_validated"]["total_questions"]
        print(f"4. Validator triggered {corrections} self-corrections out of {total} questions ({corrections/total*100:.1f}%)")
    
    # Best variant analysis
    best_entity = max(summary, key=lambda x: summary[x]['entity_recall'])
    best_speed = min(summary, key=lambda x: summary[x]['latency'])
    best_lexical = max(summary, key=lambda x: summary[x]['lexical_similarity'])
    
    print(f"\n5. Best entity recall: {best_entity} ({summary[best_entity]['entity_recall']:.3f})")
    print(f"6. Fastest: {best_speed} ({summary[best_speed]['latency']:.2f}s)")
    print(f"7. Best lexical similarity: {best_lexical} ({summary[best_lexical]['lexical_similarity']:.3f})")


if __name__ == "__main__":
    run_comparison_evaluation()
