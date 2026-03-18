import json
import time
from pathlib import Path

from evaluator import RAGEvaluator
from neo4j_retriever import Neo4jRetriever
from rag_generator import generate_answer
from vector_retriever import VectorRetriever


def retrieve_context(question: str, graph_retriever: Neo4jRetriever, vector_retriever: VectorRetriever):
    try:
        facts = graph_retriever.get_facts_from_question(question) if graph_retriever else []
    except Exception:
        facts = []

    if facts:
        context = "\n".join(
            f"- {f['entity']} {f['relation']} {f['related_entity']} ({f['entity_type']})"
            for f in facts
        )
        return context, "graph", len(facts)

    docs = vector_retriever.search(question)
    context = "\n\n".join(
        f"[{doc['source_file']} | score={doc['score']:.3f}]\n{doc['content']}" for doc in docs
    )
    return context, "vector", len(docs)


def main():
    root = Path(__file__).resolve().parent.parent
    test_file = root / "data" / "evaluation" / "test_questions.json"
    results_dir = root / "results"
    results_dir.mkdir(exist_ok=True)

    with open(test_file, "r", encoding="utf-8") as f:
        test_questions = json.load(f)

    evaluator = RAGEvaluator(use_llm_judge=False)
    graph_retriever = None
    try:
        graph_retriever = Neo4jRetriever()
    except Exception:
        graph_retriever = None
    vector_retriever = VectorRetriever()

    results = []

    for item in test_questions:
        question = item["question"]
        start = time.perf_counter()

        context, retrieval_method, retrieval_count = retrieve_context(
            question, graph_retriever, vector_retriever
        )
        answer = generate_answer(question, context)

        elapsed = time.perf_counter() - start

        scores = evaluator.evaluate(
            question=question,
            answer=answer,
            context=context,
            ground_truth=item,
        )

        results.append(
            {
                "question_id": item["id"],
                "category": item["category"],
                "question": question,
                "retrieval_method": retrieval_method,
                "retrieval_count": retrieval_count,
                "latency_seconds": round(elapsed, 4),
                "answer": answer,
                **scores,
            }
        )

        print(
            f"Q{item['id']:02d} | {retrieval_method:<6} | "
            f"faith={scores['faithfulness']:.2f} rel={scores['answer_relevance']:.2f} "
            f"ent={scores['entity_recall']:.2f} t={elapsed:.2f}s"
        )

    if graph_retriever:
        graph_retriever.close()

    with open(results_dir / "baseline_evaluation.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    avg_faith = sum(r["faithfulness"] for r in results) / len(results)
    avg_rel = sum(r["answer_relevance"] for r in results) / len(results)
    avg_ent = sum(r["entity_recall"] for r in results) / len(results)
    avg_lat = sum(r["latency_seconds"] for r in results) / len(results)
    graph_ratio = sum(1 for r in results if r["retrieval_method"] == "graph") / len(results)

    summary = {
        "questions": len(results),
        "avg_faithfulness": round(avg_faith, 4),
        "avg_answer_relevance": round(avg_rel, 4),
        "avg_entity_recall": round(avg_ent, 4),
        "avg_latency_seconds": round(avg_lat, 4),
        "graph_retrieval_ratio": round(graph_ratio, 4),
    }

    with open(results_dir / "baseline_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print("\n=== BASELINE SUMMARY ===")
    for k, v in summary.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
