import argparse
import json
import re
from pathlib import Path


def scan_markdown_vault(vault_dir: str) -> dict:
    root = Path(vault_dir)
    md_files = sorted(root.rglob("*.md"))
    stems = {p.stem.lower(): str(p.relative_to(root)) for p in md_files}

    notes = []
    broken_links = []

    for path in md_files:
        rel = str(path.relative_to(root))
        text = path.read_text(encoding="utf-8", errors="replace")
        headings = [line.lstrip("#").strip() for line in text.splitlines() if re.match(r"^#{1,6}\s+", line)]
        tags = sorted(set(re.findall(r"(?<!\w)#([A-Za-z][A-Za-z0-9_-]{1,30})", text)))
        links = re.findall(r"\[\[([^\]|]+)(?:\|[^\]]+)?\]\]", text)

        for target in links:
            target_key = target.strip().lower()
            if target_key not in stems:
                broken_links.append({"source": rel, "missing_target": target.strip()})

        notes.append(
            {
                "file": rel,
                "headings": headings,
                "tags": tags,
                "outgoing_links": links,
            }
        )

    return {
        "total_notes": len(notes),
        "broken_links_count": len(broken_links),
        "broken_links": broken_links,
        "notes": notes,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Index Markdown notes and check [[wiki-links]]")
    parser.add_argument("vault", help="Path to Markdown notes directory")
    parser.add_argument("--json", action="store_true", help="Print full JSON report")
    args = parser.parse_args()

    report = scan_markdown_vault(args.vault)
    if args.json:
        print(json.dumps(report, indent=2))
        return

    print(f"Indexed {report['total_notes']} Markdown notes | Broken links: {report['broken_links_count']}")
    for note in report["notes"]:
        title = note["headings"][0] if note["headings"] else note["file"]
        tags_str = ", ".join(f"#{t}" for t in note["tags"])
        print(f"- {note['file']} -> {title} {tags_str}")
    for bl in report["broken_links"]:
        print(f"  [BROKEN LINK] {bl['source']} references [[{bl['missing_target']}]]")


if __name__ == "__main__":
    main()
