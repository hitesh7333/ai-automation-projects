import argparse
import re
from collections import defaultdict
from pathlib import Path

TYPE_LABELS = {
    "feat": "Features",
    "fix": "Bug Fixes",
    "perf": "Performance",
    "docs": "Documentation",
    "refactor": "Refactoring",
    "chore": "Maintenance",
}


def parse_commits(lines: list[str]) -> dict[str, list[str]]:
    grouped: dict[str, list[str]] = defaultdict(list)
    pattern = re.compile(r"^(feat|fix|perf|docs|refactor|chore)(?:\([^)]+\))?!?:\s*(.+)$", re.IGNORECASE)

    for raw in lines:
        msg = raw.strip().lstrip("-* ").strip()
        if not msg:
            continue
        match = pattern.match(msg)
        if match:
            ctype = match.group(1).lower()
            desc = match.group(2).strip()
            grouped[ctype].append(desc)
        else:
            grouped["other"].append(msg)
    return grouped


def render_changelog(version: str, grouped: dict[str, list[str]]) -> str:
    out = [f"## {version}", ""]
    for ctype, label in TYPE_LABELS.items():
        items = grouped.get(ctype, [])
        if items:
            out.append(f"### {label}")
            for item in items:
                out.append(f"- {item}")
            out.append("")
    if grouped.get("other"):
        out.append("### Other Changes")
        for item in grouped["other"]:
            out.append(f"- {item}")
        out.append("")
    return "\n".join(out).strip() + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Markdown release notes from commit lines")
    parser.add_argument("commits_file", help="Text file with one commit message per line")
    parser.add_argument("--version", default="v0.1.0", help="Release version tag")
    args = parser.parse_args()

    lines = Path(args.commits_file).read_text(encoding="utf-8").splitlines()
    grouped = parse_commits(lines)
    print(render_changelog(args.version, grouped))


if __name__ == "__main__":
    main()
