import argparse
import json
import time
from datetime import datetime
from pathlib import Path


def execute_step(task: dict) -> str:
    action = task.get("action", "echo")
    payload = task.get("payload", "")
    if action == "fail_times":
        remaining = int(task.get("_failures_left", 0))
        if remaining > 0:
            task["_failures_left"] = remaining - 1
            raise RuntimeError(f"Simulated transient failure ({remaining} left)")
        return f"Recovered and completed: {payload}"
    if action == "sleep":
        delay = float(task.get("seconds", 0.2))
        time.sleep(delay)
        return f"Slept {delay}s"
    return f"Executed [{action}]: {payload}"


def run_queue(queue_path: str, base_backoff: float = 0.5) -> dict:
    path = Path(queue_path)
    data = json.loads(path.read_text(encoding="utf-8"))
    tasks = data.get("tasks", [])

    for task in tasks:
        if task.get("status") == "done":
            continue
        max_retries = int(task.get("max_retries", 2))
        attempt = 0
        while attempt <= max_retries:
            try:
                output = execute_step(task)
                task["status"] = "done"
                task["last_output"] = output
                task["updated_at"] = datetime.now().isoformat()
                break
            except Exception as exc:
                attempt += 1
                task["attempts"] = attempt
                task["last_error"] = str(exc)
                task["updated_at"] = datetime.now().isoformat()
                if attempt > max_retries:
                    task["status"] = "failed"
                else:
                    sleep_for = base_backoff * (2 ** (attempt - 1))
                    time.sleep(sleep_for)

    path.write_text(json.dumps({"tasks": tasks}, indent=2), encoding="utf-8")
    summary = {
        "total": len(tasks),
        "done": sum(1 for t in tasks if t.get("status") == "done"),
        "failed": sum(1 for t in tasks if t.get("status") == "failed"),
    }
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Run JSON-backed task queue with retries")
    parser.add_argument("queue_file", help="Path to tasks.json")
    parser.add_argument("--backoff", type=float, default=0.5, help="Base backoff seconds")
    args = parser.parse_args()

    summary = run_queue(args.queue_file, base_backoff=args.backoff)
    print("Queue summary:", summary)


if __name__ == "__main__":
    main()
