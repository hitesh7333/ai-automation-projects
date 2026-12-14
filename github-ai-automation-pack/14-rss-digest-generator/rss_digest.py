import argparse
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from urllib import request


def parse_feed_xml(xml_bytes: bytes) -> list[dict]:
    root = ET.fromstring(xml_bytes)
    items = []

    # RSS 2.0 <item>
    for item in root.findall(".//item"):
        title = (item.findtext("title") or "Untitled").strip()
        link = (item.findtext("link") or "").strip()
        pub_date = (item.findtext("pubDate") or "").strip()
        items.append({"title": title, "link": link, "date": pub_date})

    # Atom <entry>
    ns = {"atom": "http://www.w3.org/2005/Atom"}
    for entry in root.findall(".//atom:entry", ns):
        title = (entry.findtext("atom:title", default="Untitled", namespaces=ns)).strip()
        link_el = entry.find("atom:link", ns)
        link = link_el.attrib.get("href", "").strip() if link_el is not None else ""
        pub_date = (entry.findtext("atom:updated", default="", namespaces=ns) or entry.findtext("atom:published", default="", namespaces=ns)).strip()
        items.append({"title": title, "link": link, "date": pub_date})

    return items


def build_markdown_digest(entries: list[dict], keyword: str = "") -> str:
    kw = keyword.strip().lower()
    filtered = [e for e in entries if not kw or kw in e["title"].lower()]
    lines = [f"# Feed Digest ({datetime.now().strftime('%Y-%m-%d')})", ""]
    if kw:
        lines.append(f"Filter: `{keyword}` | Matches: {len(filtered)}")
        lines.append("")
    for item in filtered:
        title = item["title"]
        link = item["link"]
        date_part = f" ({item['date']})" if item["date"] else ""
        if link:
            lines.append(f"- [{title}]({link}){date_part}")
        else:
            lines.append(f"- {title}{date_part}")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a Markdown digest from an RSS/Atom feed")
    parser.add_argument("source", help="Feed URL or local XML file path")
    parser.add_argument("--keyword", default="", help="Optional case-insensitive title filter")
    parser.add_argument("-o", "--output", default="digest.md", help="Output Markdown path")
    args = parser.parse_args()

    if args.source.startswith(("http://", "https://")):
        with request.urlopen(args.source, timeout=10) as resp:
            raw = resp.read()
    else:
        raw = Path(args.source).read_bytes()

    md = build_markdown_digest(parse_feed_xml(raw), keyword=args.keyword)
    Path(args.output).write_text(md, encoding="utf-8")
    print(f"Digest written to {args.output}")


if __name__ == "__main__":
    main()
