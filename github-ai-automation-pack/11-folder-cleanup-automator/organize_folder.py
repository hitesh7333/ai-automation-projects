import argparse
import hashlib
import shutil
from pathlib import Path

CATEGORY_MAP = {
    "images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".csv", ".xlsx", ".pptx"},
    "archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "code": {".py", ".js", ".ts", ".html", ".css", ".json", ".sh", ".sql"},
    "media": {".mp4", ".mkv", ".mov", ".mp3", ".wav", ".m4a"},
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def categorize_ext(ext: str) -> str:
    low = ext.lower()
    for cat, exts in CATEGORY_MAP.items():
        if low in exts:
            return cat
    return "others"


def organize(target_dir: str, apply: bool = False) -> dict:
    root = Path(target_dir)
    seen_hashes: dict[str, str] = {}
    moves = []
    duplicates = []

    for item in sorted(root.iterdir()):
        if not item.is_file():
            continue
        digest = sha256_file(item)
        if digest in seen_hashes:
            duplicates.append({"file": item.name, "duplicate_of": seen_hashes[digest]})
            continue
        seen_hashes[digest] = item.name

        dest_dir = root / categorize_ext(item.suffix)
        dest_path = dest_dir / item.name
        moves.append({"from": str(item), "to": str(dest_path)})

        if apply:
            dest_dir.mkdir(parents=True, exist_ok=True)
            shutil.move(str(item), str(dest_path))

    return {"applied": apply, "planned_moves": moves, "duplicates": duplicates}


def main() -> None:
    parser = argparse.ArgumentParser(description="Organize files by type and detect SHA-256 duplicates")
    parser.add_argument("folder", help="Target folder path")
    parser.add_argument("--apply", action="store_true", help="Actually move files (default is dry-run)")
    args = parser.parse_args()

    res = organize(args.folder, apply=args.apply)
    mode = "APPLIED" if res["applied"] else "DRY-RUN"
    print(f"Mode: {mode} | Files to move: {len(res['planned_moves'])} | Duplicates found: {len(res['duplicates'])}")
    for m in res["planned_moves"]:
        print(f"  MOVE: {m['from']} -> {m['to']}")
    for d in res["duplicates"]:
        print(f"  DUP : {d['file']} matches {d['duplicate_of']}")


if __name__ == "__main__":
    main()
