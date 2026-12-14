import argparse
import json
import re
from pathlib import Path

PATTERNS = {
    "emails": r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
    "urls": r"https?://[^\s)\]>"']+",
    "ipv4": r"\b(?:(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.){3}(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\b",
    "dates_iso": r"\b\d{4}-\d{2}-\d{2}\b",
    "amounts": r"(?:₹|Rs\.?|INR|\$|USD|EUR)\s?\d[\d,]*(?:\.\d{1,2})?",
}


def extract_entities(text: str) -> dict[str, list[str]]:
    found: dict[str, list[str]] = {}
    for key, pattern in PATTERNS.items():
        matches = re.findall(pattern, text)
        deduped = list(dict.fromkeys(m.strip() for m in matches))
        found[key] = deduped
    return found


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract structured fields from text")
    parser.add_argument("input_file", help="Path to input text/log file")
    parser.add_argument("-o", "--output", help="Optional JSON output file path")
    args = parser.parse_args()

    raw = Path(args.input_file).read_text(encoding="utf-8", errors="replace")
    data = extract_entities(raw)
    serialized = json.dumps(data, indent=2, ensure_ascii=False)

    if args.output:
        Path(args.output).write_text(serialized, encoding="utf-8")
        print(f"Wrote extracted JSON to {args.output}")
    else:
        print(serialized)


if __name__ == "__main__":
    main()
