# CLI AI Assistant

A zero-third-party-dependency command-line AI chat client in Python with conversation memory, system prompt control, and JSON session export.

## Features
- Interactive REPL with `/help`, `/clear`, `/save`, and `/exit` commands
- Supports any OpenAI-compatible Chat Completions endpoint via environment variables
- Includes an offline demo mode when `OPENAI_API_KEY` is not set

## Usage
```bash
export OPENAI_API_KEY="your_api_key_here"
python assistant.py --model gpt-4o-mini
```
