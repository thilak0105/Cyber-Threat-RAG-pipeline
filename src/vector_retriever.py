import os
import glob
from sklearn.feature_extraction.text import TfidfVectorizer  # type: ignore
from sklearn.metrics.pairwise import cosine_similarity  # type: ignore


class VectorRetriever:
    def __init__(self, data_path="../data/raw_cti", chunk_size=300):
        # Resolve data path relative to this file so callers can run from any cwd.
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.data_path = os.path.abspath(os.path.join(base_dir, data_path))
        self.chunk_size = chunk_size
        self.chunks = []
        self.chunk_sources = []
        self._load_and_chunk_documents()
        self._build_vector_index()

    def _load_and_chunk_documents(self):
        txt_files = glob.glob(os.path.join(self.data_path, "*.txt"))

        for file in txt_files:
            with open(file, "r", encoding="utf-8") as f:
                content = f.read()

                words = content.split()
                for i in range(0, len(words), self.chunk_size):
                    chunk = " ".join(words[i:i + self.chunk_size])
                    if chunk.strip():
                        self.chunks.append(chunk)
                        self.chunk_sources.append(os.path.basename(file))

    def _build_vector_index(self):
        if not self.chunks:
            raise ValueError(
                f"No text chunks found for vector index. Checked path: {self.data_path}"
            )

        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.chunk_vectors = self.vectorizer.fit_transform(self.chunks)

    def search(self, query, top_k=3):
        query_vector = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vector, self.chunk_vectors)[0]

        ranked_indices = similarities.argsort()[::-1][:top_k]

        results = []
        for idx in ranked_indices:
            results.append({
                "source_file": self.chunk_sources[idx],
                "score": float(similarities[idx]),
                "content": self.chunks[idx]
            })

        return results