import argparse
import csv
import json
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib import request, error


def check_url(url: str, timeout: float = 5.0) -> dict:
    start = time.perf_counter()
    timestamp = datetime.now(timezone.utc).isoformat()
    try:
        req = request.Request(url, headers={"User-Agent": "EndpointHealthMonitor/1.0"})
        with request.urlopen(req, timeout=timeout) as resp:
            elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
            code = resp.getcode()
            ok = 200 <= code < 400
            return {
                "timestamp": timestamp,
                "url": url,
                "status_code": code,
                "latency_ms": elapsed_ms,
                "healthy": ok,
                "error": "",
            }
    except error.HTTPError as exc:
        elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
        return {
            "timestamp": timestamp,
            "url": url,
            "status_code": exc.code,
            "latency_ms": elapsed_ms,
            "healthy": False,
            "error": f"HTTP {exc.code}",
        }
    except Exception as exc:
        elapsed_ms = round((time.perf_counter() - start) * 1000, 2)
        return {
            "timestamp": timestamp,
            "url": url,
            "status_code": 0,
            "latency_ms": elapsed_ms,
            "healthy": False,
            "error": str(exc),
        }


def append_csv(rows: list[dict], csv_path: str) -> None:
    path = Path(csv_path)
    write_header = not path.exists()
    fieldnames = ["timestamp", "url", "status_code", "latency_ms", "healthy", "error"]
    with path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if write_header:
            writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Check HTTP endpoint health and latency")
    parser.add_argument("urls", nargs="+", help="One or more URLs to check")
    parser.add_argument("--timeout", type=float, default=5.0, help="Request timeout in seconds")
    parser.add_argument("--csv", default="health_log.csv", help="CSV log file path")
    parser.add_argument("--json", action="store_true", help="Print JSON output")
    args = parser.parse_args()

    results = [check_url(u, timeout=args.timeout) for u in args.urls]
    append_csv(results, args.csv)

    if args.json:
        print(json.dumps(results, indent=2))
        return

    for r in results:
        state = "UP" if r["healthy"] else "DOWN"
        print(f"[{state}] {r['url']} -> status={r['status_code']} latency={r['latency_ms']}ms {r['error']}")


if __name__ == "__main__":
    main()
