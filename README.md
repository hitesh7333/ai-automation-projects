# AI Automation Projects

A collection of **18 standalone Python mini-projects** for AI workflows, text processing, and everyday automation. Each project lives in its own folder under [`github-ai-automation-pack/`](github-ai-automation-pack/) with its own README and runnable script.

Most projects use **only the Python standard library**, so you can run them right away with no `pip install`.

---

## Projects

| # | Project | Folder | What it does |
|---|---|---|---|
| 01 | CLI AI Assistant | [`01-cli-ai-assistant`](github-ai-automation-pack/01-cli-ai-assistant) | Interactive terminal assistant with multi-turn memory, system prompt, `/save` to JSON, and an offline demo mode when no API key is set. Works with any OpenAI-compatible API. |
| 02 | Prompt Engineer Studio | [`02-prompt-engineer-studio`](github-ai-automation-pack/02-prompt-engineer-studio) | Turns rough ideas into structured, role-based prompts with constraints, examples, and output schemas. |
| 03 | FAQ & Intent Chatbot | [`03-faq-intent-chatbot`](github-ai-automation-pack/03-faq-intent-chatbot) | Rule-based + TF-IDF cosine similarity chatbot with confidence thresholds and JSON knowledge base support. |
| 04 | Local RAG Document Search | [`04-rag-document-search`](github-ai-automation-pack/04-rag-document-search) | Chunks local documents, ranks passages with TF-IDF, and returns the top matches with source and chunk IDs. |
| 05 | Extractive Text Summarizer | [`05-text-summarizer-extractor`](github-ai-automation-pack/05-text-summarizer-extractor) | Ranks sentences by normalized term frequency and extracts the top keywords — no heavy ML dependencies. |
| 06 | Rule-Based Sentiment Analyzer | [`06-rule-sentiment-analyzer`](github-ai-automation-pack/06-rule-sentiment-analyzer) | Classifies text polarity with negation handling and intensifiers. Returns score, label, and matched cue words. |
| 07 | Structured JSON Extractor | [`07-structured-json-extractor`](github-ai-automation-pack/07-structured-json-extractor) | Pulls emails, URLs, IPv4 addresses, dates, and currency amounts from free text into structured JSON. |
| 08 | Markdown Note Indexer | [`08-markdown-note-indexer`](github-ai-automation-pack/08-markdown-note-indexer) | Scans a Markdown folder for headings, `#tags`, and `[[wiki-links]]`, and reports broken links with a clean index. |
| 09 | Task Queue Runner | [`09-task-queue-runner`](github-ai-automation-pack/09-task-queue-runner) | Runs jobs from a JSON queue with automatic retries, exponential backoff, and status persistence. |
| 10 | API Health Monitor | [`10-api-health-monitor`](github-ai-automation-pack/10-api-health-monitor) | Checks HTTP/HTTPS endpoints, measures latency in ms, logs results to CSV, and supports JSON output. |
| 11 | Folder Cleanup Automator | [`11-folder-cleanup-automator`](github-ai-automation-pack/11-folder-cleanup-automator) | Sorts files into category folders by extension and finds duplicate files by SHA-256 hash. Dry-run by default. |
| 12 | Batch Rename Tool | [`12-batch-rename-tool`](github-ai-automation-pack/12-batch-rename-tool) | Renames files with sequential numbering, case normalization, or regex find/replace, with a preview step. |
| 13 | Env Config Validator | [`13-env-config-validator`](github-ai-automation-pack/13-env-config-validator) | Validates `.env` or JSON config files against a schema of required keys and non-empty rules. |
| 14 | RSS Digest Generator | [`14-rss-digest-generator`](github-ai-automation-pack/14-rss-digest-generator) | Fetches RSS/Atom feeds, filters entries by keyword, and builds a clean Markdown digest. |
| 15 | Webhook Event Router | [`15-webhook-event-router`](github-ai-automation-pack/15-webhook-event-router) | Validates incoming JSON webhook payloads against required fields and routes them to handler rules. |
| 16 | Codebase Stats Scanner | [`16-codebase-stats-scanner`](github-ai-automation-pack/16-codebase-stats-scanner) | Summarizes file counts, code lines, blank lines, and comment lines per file extension. |
| 17 | Changelog Release Builder | [`17-changelog-release-builder`](github-ai-automation-pack/17-changelog-release-builder) | Groups conventional commits (`feat:`, `fix:`, `docs:`, etc.) into structured Markdown release notes. |
| 18 | Secret Pattern Scanner | [`18-secret-pattern-scanner`](github-ai-automation-pack/18-secret-pattern-scanner) | Scans files for common API key/token patterns before you push to GitHub. |

---

## Run a project

Requirements: **Python 3.9+**. No third-party packages are needed for most projects.

```bash
cd github-ai-automation-pack/01-cli-ai-assistant
python3 assistant.py
```

Project 01 uses a live model only when `OPENAI_API_KEY` is set. Without a key it runs in offline demo mode. Other projects accept their inputs as command-line arguments — see each folder's README.

---

## Repository layout

```text
github-ai-automation-pack/
├── 01-cli-ai-assistant/
├── 02-prompt-engineer-studio/
├── ...
└── 18-secret-pattern-scanner/
```

Each folder is self-contained: one README, one script, and sample input files where needed.
