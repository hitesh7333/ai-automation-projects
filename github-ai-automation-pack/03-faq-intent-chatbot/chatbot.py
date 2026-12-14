import json
import math
import re
from collections import Counter


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9_]+", text.lower())


class IntentChatbot:
    def __init__(self, entries: list[dict], threshold: float = 0.2):
        self.entries = entries
        self.threshold = threshold
        self._build_index()

    def _build_index(self) -> None:
        docs = []
        for entry in self.entries:
            combined = " ".join(entry.get("patterns", []) + [entry.get("tag", "")])
            docs.append(tokenize(combined))

        n_docs = max(len(docs), 1)
        df: Counter[str] = Counter()
        for tokens in docs:
            for term in set(tokens):
                df[term] += 1

        self.idf = {term: math.log((1 + n_docs) / (1 + count)) + 1.0 for term, count in df.items()}
        self.doc_vectors = [self._tfidf_vector(tokens) for tokens in docs]

    def _tfidf_vector(self, tokens: list[str]) -> dict[str, float]:
        tf = Counter(tokens)
        total = max(len(tokens), 1)
        vec = {}
        for term, count in tf.items():
            if term in self.idf:
                vec[term] = (count / total) * self.idf[term]
        norm = math.sqrt(sum(v * v for v in vec.values()))
        if norm > 0:
            for k in vec:
                vec[k] /= norm
        return vec

    @staticmethod
    def _cosine(v1: dict[str, float], v2: dict[str, float]) -> float:
        if len(v1) > len(v2):
            v1, v2 = v2, v1
        return sum(val * v2.get(k, 0.0) for k, val in v1.items())

    def reply(self, message: str) -> dict:
        msg_clean = message.strip().lower()
        for entry in self.entries:
            for exact in entry.get("exact_matches", []):
                if msg_clean == exact.lower():
                    return {
                        "tag": entry["tag"],
                        "confidence": 1.0,
                        "response": entry["response"],
                    }

        q_vec = self._tfidf_vector(tokenize(message))
        best_score = 0.0
        best_entry = None
        for entry, d_vec in zip(self.entries, self.doc_vectors):
            score = self._cosine(q_vec, d_vec)
            if score > best_score:
                best_score = score
                best_entry = entry

        if best_entry is not None and best_score >= self.threshold:
            return {
                "tag": best_entry["tag"],
                "confidence": round(best_score, 4),
                "response": best_entry["response"],
            }

        return {
            "tag": "fallback",
            "confidence": round(best_score, 4),
            "response": "I could not find a confident match for that. Try rephrasing or ask about pricing, hours, or support.",
        }


def load_kb(path: str) -> list[dict]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main() -> None:
    kb = load_kb("sample_kb.json")
    bot = IntentChatbot(kb, threshold=0.15)
    print("FAQ Chatbot ready. Type 'quit' to exit.")
    while True:
        user_msg = input("You: ").strip()
        if not user_msg or user_msg.lower() == "quit":
            break
        result = bot.reply(user_msg)
        print(f"Bot [{result['tag']} | {result['confidence']}]: {result['response']}")


if __name__ == "__main__":
    main()
