import argparse
import json
from collections import defaultdict
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", ".idea", ".vscode"}


def analyze_repo(repo_dir: str) -> dict:
    root = Path(repo_dir)
    stats = defaultdict(lambda: {"files": 0, "total_lines": 0, "code_lines": 0, "blank_lines": 0})

    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue

        ext = path.suffix.lower() if path.suffix else "<no_ext>"
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue

        bucket = stats[ext]
        bucket["files"] += 1
        bucket["total_lines"] += len(lines)
        for line in lines:
            if line.strip():
                bucket["code_lines"] += 1
            else:
                bucket["blank_lines"] += 1

    ordered = dict(sorted(stats.items(), key=lambda kv: kv[1]["code_lines"], reverse=True))
    return {"root": str(root.resolve()), "by_extension": ordered}


def main() -> None:
    parser = argparse.ArgumentParser(description="Count files and lines by extension in a repository")
    parser.add_argument("path", nargs="?", default=".", help="Repository root directory")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    report = analyze_repo(args.path)
    if args.json:
        print(json.dumps(report, indent=2))
        return

    print(f"Repository: {report['root']}")
    print(f"{'Extension':<12} {'Files':>6} {'CodeLines':>10} {'Blank':>7}")
    print("-" * 39)
    for ext, s in report["by_extension"].items():
        print(f"{ext:<12} {s['files']:>6} {s['code_lines']:>10} {s['blank_lines']:>7}")


if __name__ == "__main__":
    main()
