import os
import re
from typing import Dict, List

from groq import Groq  # type: ignore


class RAGEvaluator:
    """Evaluate retrieval and answer quality for RAG outputs."""

    def __init__(self, use_llm_judge: bool = False):
        self.use_llm_judge = use_llm_judge and bool(os.getenv("GROQ_API_KEY"))
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY")) if self.use_llm_judge else None

    def evaluate(
        self,
        question: str,
        answer: str,
        context: str,
        ground_truth: Dict,
    ) -> Dict:
        expected_entities = ground_truth.get("expected_entities", [])
        reference_answer = ground_truth.get("reference_answer", "")

        entity_recall = self.compute_entity_recall(answer, expected_entities)
        context_entity_coverage = self.compute_entity_recall(context, expected_entities)
        lexical_similarity = self.lexical_similarity(answer, reference_answer)

        result = {
            "entity_recall": round(entity_recall, 4),
            "context_entity_coverage": round(context_entity_coverage, 4),
            "lexical_similarity": round(lexical_similarity, 4),
        }

        if self.use_llm_judge:
            result["faithfulness"] = round(self.judge_faithfulness(question, context, answer), 4)
            result["answer_relevance"] = round(self.judge_answer_relevance(question, answer), 4)
        else:
            # Proxy scores when LLM judge is disabled.
            result["faithfulness"] = round(min(5.0, 1.0 + 4.0 * context_entity_coverage), 4)
            result["answer_relevance"] = round(min(5.0, 1.0 + 4.0 * lexical_similarity), 4)

        return result

    @staticmethod
    def _tokenize(text: str) -> List[str]:
        return re.findall(r"[a-zA-Z0-9_\-]+", text.lower())

    def lexical_similarity(self, text_a: str, text_b: str) -> float:
        a = set(self._tokenize(text_a))
        b = set(self._tokenize(text_b))
        if not a or not b:
            return 0.0
        return len(a & b) / len(a | b)

    def compute_entity_recall(self, text: str, expected_entities: List[str]) -> float:
        if not expected_entities:
            return 1.0
        text_lower = text.lower()
        found = sum(1 for entity in expected_entities if entity.lower() in text_lower)
        return found / len(expected_entities)

    def _judge_with_llm(self, prompt: str) -> float:
        if not self.client:
            return 3.0
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            temperature=0,
        )
        raw = (response.choices[0].message.content or "3").strip()
        match = re.search(r"([1-5](?:\.\d+)?)", raw)
        if not match:
            return 3.0
        score = float(match.group(1))
        return min(5.0, max(1.0, score))

    def judge_faithfulness(self, question: str, context: str, answer: str) -> float:
        prompt = f"""
Question: {question}
Context: {context}
Answer: {answer}

Rate faithfulness from 1 to 5:
1 = fabricated, not grounded in context
5 = fully grounded in context
Return number only.
"""
        return self._judge_with_llm(prompt)

    def judge_answer_relevance(self, question: str, answer: str) -> float:
        prompt = f"""
Question: {question}
Answer: {answer}

Rate answer relevance from 1 to 5:
1 = irrelevant
5 = directly and completely addresses the question
Return number only.
"""
        return self._judge_with_llm(prompt)
