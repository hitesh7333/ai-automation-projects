import argparse
import re
from collections import Counter
from pathlib import Path

STOPWORDS = {
    "the", "is", "are", "was", "were", "be", "been", "being", "a", "an", "and",
    "or", "but", "if", "then", "else", "for", "of", "on", "in", "to", "from",
    "with", "as", "by", "at", "it", "this", "that", "these", "those", "which",
    "who", "whom", "whose", "what", "when", "where", "why", "how", "all", "each",
    "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only",
    "own", "same", "so", "than", "too", "very", "can", "will", "just", "should",
    "now", "into", "over", "after", "before", "between", "under", "again", "further",
    "once", "here", "there", "both", "during", "while", "about", "above", "below",
    "up", "down", "out", "off", "he", "she", "they", "them", "their", "we", "our",
    "you", "your", "i", "me", "my", "has", "have", "had", "do", "does", "did",
}


def split_sentences(text: str) -> list[str]:
    cleaned = re.sub(r"\s+", " ", text).strip()
    parts = re.split(r"(?<=[.!?])\s+", cleaned)
    return [s.strip() for s in parts if len(s.strip().split()) >= 4]


def content_words(text: str) -> list[str]:
    tokens = re.findall(r"[a-z]{3,}", text.lower())
    return [t for t in tokens if t not in STOPWORDS]


def summarize(text: str, num_sentences: int = 3, top_keywords: int = 8) -> dict:
    sentences = split_sentences(text)
    words = content_words(text)
    freq = Counter(words)
    max_freq = max(freq.values(), default=1)
    norm_freq = {w: c / max_freq for w, c in freq.items()}

    scored_sentences = []
    for idx, sent in enumerate(sentences):
        s_words = content_words(sent)
        if not s_words:
            continue
        score = sum(norm_freq.get(w, 0.0) for w in s_words) / len(s_words)
        scored_sentences.append((score, idx, sent))

    top_picks = sorted(scored_sentences, key=lambda x: x[0], reverse=True)[:num_sentences]
    top_picks.sort(key=lambda x: x[1])

    return {
        "keywords": [word for word, _ in freq.most_common(top_keywords)],
        "summary": " ".join(sent for _, _, sent in top_picks),
        "selected_sentences": [
            {"index": idx, "score": round(score, 4), "sentence": sent}
            for score, idx, sent in top_picks
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Extractive Text Summarizer")
    parser.add_argument("input_file", help="Path to text or markdown file")
    parser.add_argument("--sentences", type=int, default=3, help="Number of summary sentences")
    parser.add_argument("--keywords", type=int, default=8, help="Number of top keywords")
    args = parser.parse_args()

    text = Path(args.input_file).read_text(encoding="utf-8", errors="replace")
    result = summarize(text, num_sentences=args.sentences, top_keywords=args.keywords)
    print("Top Keywords:", ", ".join(result["keywords"]))
    print("\nSummary:\n" + result["summary"])


if __name__ == "__main__":
    main()
