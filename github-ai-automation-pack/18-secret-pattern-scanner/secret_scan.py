import argparse
import re
from pathlib import Path

SKIP_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv"}
RULES = {
    "private_key_block": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "bearer_token": re.compile(r"(?i)bearer\s+[A-Za-z0-9\-._~+/]+=*"),
    "api_key_assignment": re.compile(r"(?i)(?:api_key|secret_key|access_token|password)\s*[:=]\s*['"][^'"]{8,}['"]"),
}


def scan_path(target: str) -> list[dict]:
    root = Path(target)
    findings = []
    files = [root] if root.is_file() else sorted(root.rglob("*"))

    for path in files:
        if any(part in SKIP_DIRS for part in path.parts) or not path.is_file():
            continue
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        for line_no, line in enumerate(lines, start=1):
            for rule_name, regex in RULES.items():
                if regex.search(line):
                    findings.append(
                        {
                            "file": str(path),
                            "line": line_no,
                            "rule": rule_name,
                        }
                    )
    return findings


def main() -> None:
    parser = argparse.ArgumentParser(description="Scan files for accidental hardcoded secrets")
    parser.add_argument("target", nargs="?", default=".", help="File or directory to scan")
    args = parser.parse_args()

    findings = scan_path(args.target)
    if not findings:
        print("No obvious secret patterns detected.")
        return
    print(f"Found {len(findings)} potential secret pattern(s):")
    for f in findings:
        print(f"  {f['file']}:{f['line']} [{f['rule']}]")


if __name__ == "__main__":
    main()
