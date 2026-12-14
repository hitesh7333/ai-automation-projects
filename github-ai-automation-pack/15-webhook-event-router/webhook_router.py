import argparse
import json
from pathlib import Path


def route_event(payload: dict, routes: dict[str, str]) -> dict:
    event = payload.get("event")
    if not event:
        return {"status": "rejected", "reason": "Missing 'event' field"}

    target = routes.get(event)
    if not target:
        return {"status": "ignored", "event": event, "reason": "No route configured"}

    return {
        "status": "routed",
        "event": event,
        "target": target,
        "data_keys": sorted(list(payload.keys())),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Route JSON webhook payloads based on event type")
    parser.add_argument("payload_file", help="Path to JSON event payload")
    parser.add_argument(
        "--routes",
        default='{"payment.succeeded": "billing_worker", "user.signup": "onboarding_worker"}',
        help="JSON string mapping event names to target handlers",
    )
    args = parser.parse_args()

    payload = json.loads(Path(args.payload_file).read_text(encoding="utf-8"))
    routes = json.loads(args.routes)
    result = route_event(payload, routes)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
