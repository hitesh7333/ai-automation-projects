import argparse
import re

POSITIVE_WORDS = {
    "good", "great", "awesome", "excellent", "love", "loved", "helpful", "fast",
    "clean", "smooth", "reliable", "improved", "clear", "accurate", "easy", "best",
}
NEGATIVE_WORDS = {
    "bad", "terrible", "awful", "slow", "buggy", "broken", "confusing", "failed",
    "error", "hard", "worst", "poor", "crash", "crashes", "annoying", "waste",
}
NEGATIONS = {"not", "no", "never", "neither", "hardly", "barely", "cant", "cannot", "dont", "wont"}
INTENSIFIERS = {"very", "really", "super", "extremely", "so", "highly"}


def analyze_sentiment(text: str) -> dict:
    tokens = re.findall(r"[a-z']+", text.lower())
    score = 0.0
    hits = []

    for i, tok in enumerate(tokens):
        clean = tok.replace("'", "")
        prev_window = [t.replace("'", "") for t in tokens[max(0, i - 2) : i]]
        negated = any(w in NEGATIONS for w in prev_window)
        boosted = any(w in INTENSIFIERS for w in prev_window)
        mult = 1.5 if boosted else 1.0

        if clean in POSITIVE_WORDS:
            val = (-1.0 if negated else 1.0) * mult
            score += val
            hits.append({"token": tok, "negated": negated, "delta": val})
        elif clean in NEGATIVE_WORDS:
            val = (1.0 if negated else -1.0) * mult
            score += val
            hits.append({"token": tok, "negated": negated, "delta": val})

    if score > 0.5:
        label = "positive"
    elif score < -0.5:
        label = "negative"
    else:
        label = "neutral"

    return {
        "label": label,
        "score": round(score, 2),
        "token_count": len(tokens),
        "hits": hits,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze text sentiment")
    parser.add_argument("text", help="Input text string")
    args = parser.parse_args()

    res = analyze_sentiment(args.text)
    print(f"Sentiment: {res['label'].upper()} (score: {res['score']})")
    if res["hits"]:
        print("Matched cues:", ", ".join(f"{h['token']}({h['delta']:+g})" for h in res["hits"]))


if __name__ == "__main__":
    main()
