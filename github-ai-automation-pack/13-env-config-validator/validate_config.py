import argparse
import json
import sys
from pathlib import Path


def parse_dotenv(path: Path) -> dict[str, str]:
    values: dict[str, str] = {}
    for line_no, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            raise ValueError(f"Line {line_no}: missing '=' delimiter")
        key, val = line.split("=", 1)
        values[key.strip()] = val.strip().strip('"').strip("'")
    return values


def validate(config: dict, schema: dict) -> list[str]:
    errors: list[str] = []
    required = schema.get("required", [])
    types = schema.get("types", {})

    for key in required:
        if key not in config or str(config[key]).strip() == "":
            errors.append(f"Missing or empty required key: {key}")

    for key, expected_type in types.items():
        if key not in config:
            continue
        val = config[key]
        if expected_type == "int":
            try:
                int(val)
            except (ValueError, TypeError):
                errors.append(f"Key '{key}' must be an integer, got '{val}'")
        elif expected_type == "bool":
            if str(val).lower() not in {"true", "false", "1", "0", "yes", "no"}:
                errors.append(f"Key '{key}' must be a boolean, got '{val}'")

    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate .env or JSON config against schema")
    parser.add_argument("config_file", help="Path to .env or .json file")
    parser.add_argument("schema_file", help="Path to JSON schema file")
    args = parser.parse_args()

    cfg_path = Path(args.config_file)
    schema = json.loads(Path(args.schema_file).read_text(encoding="utf-8"))
    cfg = json.loads(cfg_path.read_text(encoding="utf-8")) if cfg_path.suffix.lower() == ".json" else parse_dotenv(cfg_path)

    errors = validate(cfg, schema)
    if errors:
        print("Validation FAILED:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)
    print("Validation PASSED.")


if __name__ == "__main__":
    main()
