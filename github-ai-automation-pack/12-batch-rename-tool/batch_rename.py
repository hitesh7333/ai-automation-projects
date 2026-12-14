import argparse
import re
from pathlib import Path


def plan_renames(
    folder: str,
    prefix: str = "",
    suffix: str = "",
    find: str = "",
    replace: str = "",
    lowercase: bool = False,
    pad: int = 3,
) -> list[tuple[Path, Path]]:
    root = Path(folder)
    files = sorted([p for p in root.iterdir() if p.is_file()])
    plan: list[tuple[Path, Path]] = []

    for idx, src in enumerate(files, start=1):
        stem = src.stem
        if find:
            stem = re.sub(find, replace, stem)
        if lowercase:
            stem = stem.lower()
        num_prefix = f"{idx:0{pad}d}_" if prefix == "__NUM__" else prefix
        new_name = f"{num_prefix}{stem}{suffix}{src.suffix}"
        dst = src.with_name(new_name)
        if dst != src:
            plan.append((src, dst))

    return plan


def main() -> None:
    parser = argparse.ArgumentParser(description="Batch rename files safely")
    parser.add_argument("folder", help="Target directory")
    parser.add_argument("--prefix", default="", help="Prefix to prepend (use __NUM__ for index)")
    parser.add_argument("--suffix", default="", help="Suffix to append before extension")
    parser.add_argument("--find", default="", help="Regex pattern to replace in filename stem")
    parser.add_argument("--replace", default="", help="Replacement string for --find")
    parser.add_argument("--lowercase", action="store_true", help="Convert stem to lowercase")
    parser.add_argument("--apply", action="store_true", help="Execute renames (default previews only)")
    args = parser.parse_args()

    plan = plan_renames(
        args.folder,
        prefix=args.prefix,
        suffix=args.suffix,
        find=args.find,
        replace=args.replace,
        lowercase=args.lowercase,
    )
    print(f"Planned renames: {len(plan)} ({'APPLY' if args.apply else 'PREVIEW'})")
    for src, dst in plan:
        print(f"  {src.name} -> {dst.name}")
        if args.apply:
            src.rename(dst)


if __name__ == "__main__":
    main()
