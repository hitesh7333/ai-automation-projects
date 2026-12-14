import argparse
import math
import re
from collections import Counter
from pathlib import Path


def chunk_text(text: str, chunk_size: int = 350, overlap: int = 60) -> list[str]:
    clean = re.sub(r"\s+", " ", text).strip()
    if not clean:
        return []
    step = max(chunk_size - overlap, 1)
    chunks = []
    for start in range(0, len(clean), step):
        piece = clean[start : start + chunk_size].strip()
        if piece:
            chunks.append(piece)
        if start + chunk_size >= len(clean):
            break
    return chunks


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9_]+", text.lower())


class LocalRetriever:
    def __init__(self, docs_dir: str, chunk_size: int = 350, overlap: int = 60):
        self.records: list[dict] = []
        for path in sorted(Path(docs_dir).rglob("*")):
            if path.is_file() and path.suffix.lower() in {".txt", ".md", ".py", ".json", ".csv"}:
                content = path.read_text(encoding="utf-8", errors="replace")
                for idx, chunk in enumerate(chunk_text(content, chunk_size, overlap)):
                    self.records.append(
                        {
                            "source": str(path),
                            "chunk_id": idx,
                            "text": chunk,
                            "tokens": tokenize(chunk),
                        }
                    )
        self._build_index()

    def _build_index(self) -> None:
        n_docs = max(len(self.records), 1)
        df: Counter[str] = Counter()
        for rec in self.records:
            for term in set(rec["tokens"]):
                df[term] += 1
        self.idf = {term: math.log((1 + n_docs) / (1 + c)) + 1.0 for term, c in df.items()}
        self.vectors = [self._vectorize(rec["tokens"]) for rec in self.records]

    def _vectorize(self, tokens: list[str]) -> dict[str, float]:
        tf = Counter(tokens)
        total = max(len(tokens), 1)
        vec = {t: (cnt / total) * self.idf[t] for t, cnt in tf.items() if t in self.idf}
        norm = math.sqrt(sum(v * v for v in vec.values()))
        if norm > 0:
            for k in vec:
                vec[k] /= norm
        return vec

    def search(self, query: str, top_k: int = 3) -> list[dict]:
        q_vec = self._vectorize(tokenize(query))
        scored = []
        for rec, d_vec in zip(self.records, self.vectors):
            score = sum(val * d_vec.get(k, 0.0) for k, val in q_vec.items())
            if score > 0:
                scored.append((score, rec))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [
            {
                "score": round(score, 4),
                "source": rec["source"],
                "chunk_id": rec["chunk_id"],
                "text": rec["text"],
            }
            for score, rec in scored[:top_k]
        ]


def main() -> None:
    parser = argparse.ArgumentParser(description="Search local documents with TF-IDF chunk retrieval")
    parser.add_argument("folder", help="Directory containing text/markdown files")
    parser.add_argument("query", help="Search query")
    parser.add_argument("--top-k", type=int, default=3, help="Number of results")
    args = parser.parse_args()

    retriever = LocalRetriever(args.folder)
    results = retriever.search(args.query, top_k=args.top_k)
    if not results:
        print("No matching passages found.")
        return
    for rank, item in enumerate(results, start=1):
        print(f"--- Result #{rank} | Score: {item['score']} | {item['source']} [chunk {item['chunk_id']}] ---")
        print(item["text"])


if __name__ == "__main__":
    main()
