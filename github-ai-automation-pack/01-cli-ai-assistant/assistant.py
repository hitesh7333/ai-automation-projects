import argparse
import json
import os
from datetime import datetime
from urllib import request, error


def call_openai_compatible(api_key: str, base_url: str, model: str, messages: list[dict], temperature: float) -> str:
    url = base_url.rstrip("/") + "/chat/completions"
    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }
    data = json.dumps(payload).encode("utf-8")
    req = request.Request(
        url,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with request.urlopen(req, timeout=30) as resp:
            body = json.loads(resp.read().decode("utf-8"))
            return body["choices"][0]["message"]["content"]
    except error.HTTPError as exc:
        detail = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"HTTP {exc.code}: {detail}") from exc


def offline_fallback(user_prompt: str) -> str:
    words = [w.strip(".,!?") for w in user_prompt.split() if len(w.strip(".,!?")) > 3]
    key_topics = ", ".join(words[:5]) if words else "general query"
    return (
        "[Offline Demo Mode - Set OPENAI_API_KEY for live model responses]\n"
        f"Received prompt: {user_prompt}\n"
        f"Key terms detected: {key_topics}"
    )


def save_session(history: list[dict], output_path: str) -> None:
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "saved_at": datetime.now().isoformat(),
                "messages": history,
            },
            f,
            indent=2,
            ensure_ascii=False,
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Lightweight CLI AI Assistant")
    parser.add_argument("--model", default=os.getenv("AI_MODEL", "gpt-4o-mini"), help="Model identifier")
    parser.add_argument(
        "--base-url",
        default=os.getenv("AI_BASE_URL", "https://api.openai.com/v1"),
        help="OpenAI-compatible API base URL",
    )
    parser.add_argument("--system", default="You are a concise, helpful technical assistant.", help="System prompt")
    parser.add_argument("--temperature", type=float, default=0.7, help="Sampling temperature")
    args = parser.parse_args()

    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    history: list[dict] = [{"role": "system", "content": args.system}]

    print("CLI AI Assistant started. Type /help for commands, /exit to quit.")
    while True:
        try:
            user_input = input("\nYou> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not user_input:
            continue
        if user_input == "/exit":
            print("Goodbye.")
            break
        if user_input == "/help":
            print("Commands: /help, /clear, /save <filename.json>, /exit")
            continue
        if user_input == "/clear":
            history = [{"role": "system", "content": args.system}]
            print("Conversation cleared.")
            continue
        if user_input.startswith("/save"):
            parts = user_input.split(maxsplit=1)
            filename = parts[1].strip() if len(parts) > 1 and parts[1].strip() else "chat_history.json"
            save_session(history, filename)
            print(f"Saved conversation to {filename}")
            continue

        history.append({"role": "user", "content": user_input})
        try:
            if api_key:
                reply = call_openai_compatible(api_key, args.base_url, args.model, history, args.temperature)
            else:
                reply = offline_fallback(user_input)
        except Exception as exc:
            reply = f"Error calling API: {exc}"

        history.append({"role": "assistant", "content": reply})
        print(f"\nAssistant> {reply}")


if __name__ == "__main__":
    main()
