from groq import Groq  # type: ignore
from neo4j_retriever import Neo4jRetriever
from vector_retriever import VectorRetriever
import os

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY is not set.")
client = Groq(api_key=api_key)


def generate_answer(question, context_text):
    prompt = f"""
You are a cybersecurity threat intelligence assistant.

Answer the question using ONLY the context below.
Do NOT add any information that is not present.

Context:
{context_text}

{question}

Answer:
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content.strip()


if __name__ == "__main__":
    graph_retriever = Neo4jRetriever()
    vector_retriever = VectorRetriever()

    question = "What tools are used in Phishing?"

    facts = graph_retriever.get_facts_from_question(question)
    print("Retrieved graph facts:", facts)

    if facts:
        context = "\n".join(
            f"- {f['entity']} {f['relation']} {f['related_entity']} ({f['entity_type']})"
            for f in facts
        )
        print("Using Graph RAG.")
    else:
        print("Graph returned no facts. Using Vector fallback.")
        docs = vector_retriever.search(question)
        context = "\n\n".join(
            f"[{doc['source_file']} | score={doc['score']:.3f}]\n{doc['content']}"
            for doc in docs
        )

    answer = generate_answer(question, context)

    print("\n--- FINAL ANSWER ---\n")
    print(answer)

    graph_retriever.close()