# GitHub Starter Pack — 18 AI & Automation Projects

Ready-to-upload Python & automation mini-projects designed to populate a fresh GitHub account cleanly.

| # | Project | Folder | Summary |
|---|---------|--------|---------|
| 1 | CLI AI Assistant | `01-cli-ai-assistant` | Interactive terminal AI assistant supporting multi-turn conversation, system prompts, and JSON chat history export. |
| 2 | Prompt Engineer Studio | `02-prompt-engineer-studio` | Structured prompt builder that turns rough ideas into role-based prompts with constraints, few-shot examples, and output schemas. |
| 3 | FAQ & Intent Chatbot | `03-faq-intent-chatbot` | Rule + TF-IDF cosine similarity chatbot engine with confidence thresholds, fallback handling, and knowledge-base JSON support. |
| 4 | Local RAG Document Search | `04-rag-document-search` | Chunks text/markdown documents with overlap, indexes paragraphs with TF-IDF, and returns top matching passages with citations. |
| 5 | Extractive Text Summarizer & Key Terms | `05-text-summarizer-extractor` | Scores sentences by normalized term frequency and extracts top keywords without heavy ML dependencies. |
| 6 | Rule-Based Sentiment & Tone Analyzer | `06-rule-sentiment-analyzer` | Analyzes text polarity with negation handling and intensifiers, returning score, label, and matched cue words. |
| 7 | Regex & Schema Log/Text Extractor | `07-structured-json-extractor` | Extracts emails, URLs, IPv4 addresses, dates, and currency amounts from unstructured notes into structured JSON. |
| 8 | Markdown Vault Indexer & Backlink Checker | `08-markdown-note-indexer` | Scans a Markdown folder for headings, tags (#tag), and [[wiki-links]], reporting broken links and a clean index. |
| 9 | JSON Task Queue & Retry Runner | `09-task-queue-runner` | Runs jobs from a JSON queue with automatic retries, exponential backoff, and status persistence. |
| 10 | HTTP Endpoint Health & Latency Monitor | `10-api-health-monitor` | Checks one or more HTTP/HTTPS URLs, measures response time in ms, logs history to CSV, and alerts on failures. |
| 11 | Smart Folder Organizer & Deduplicator | `11-folder-cleanup-automator` | Safely sorts files into category folders by extension and detects duplicate files by SHA-256 hash (dry-run by default). |
| 12 | Batch File Renamer with Prefix & Regex | `12-batch-rename-tool` | Renames files in a directory with sequential numbering, case normalization, or regex find/replace with preview. |
| 13 | Dotenv & Config Schema Validator | `13-env-config-validator` | Validates `.env` or JSON config files against a schema of required keys, types, and non-empty rules. |
| 14 | RSS/Atom Feed Digest Generator | `14-rss-digest-generator` | Fetches RSS/Atom XML feeds, filters entries by keyword, and builds a clean Markdown daily digest. |
| 15 | Local Webhook Payload Router CLI | `15-webhook-event-router` | Validates incoming JSON webhook payloads against required event fields and routes them to handler rules. |
| 16 | Repository Line & Extension Counter | `16-codebase-stats-scanner` | Summarizes file counts, code lines, blank lines, and comment lines per file extension while skipping `.git` and caches. |
| 17 | Release Notes & Changelog Generator | `17-changelog-release-builder` | Groups conventional commit messages (`feat:`, `fix:`, `docs:`, etc.) into structured Markdown release notes. |
| 18 | Basic Secret & Key Pattern Scanner | `18-secret-pattern-scanner` | Scans files for common accidental API key/token patterns and high-entropy assignments before pushing to GitHub. |

## How to Upload to GitHub
1. Extract the zip file on your machine.
2. Create a new repository on GitHub (or upload individual folders as separate repositories).
3. Run `git init`, `git add .`, `git commit -m "feat: add initial AI and automation projects"`, and push to your remote.
