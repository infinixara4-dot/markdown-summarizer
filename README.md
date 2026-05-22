# Markdown Summarizer

AI-powered markdown file summarizer. Reads `.md` files and generates concise summaries using any OpenAI-compatible API.

## Setup

```bash
export AI_API_URL="https://api.openai.com/v1"
export AI_API_KEY="your-key"
export AI_MODEL="gpt-4o-mini"  # optional
```

## Usage

```bash
python3 summarizer.py README.md
python3 summarizer.py docs/*.md --max-words 50
python3 summarizer.py notes.md --output summary.md
```

## Features

- Summarize single or multiple markdown files
- Configurable summary length
- Works with any OpenAI-compatible API (OpenAI, MiMo, DeepSeek, etc.)
- Output to stdout or file
