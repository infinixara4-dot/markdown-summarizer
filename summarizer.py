#!/usr/bin/env python3
"""
Markdown Summarizer — Summarize markdown files using AI API.
Reads .md files and generates concise summaries.
"""

import os
import sys
import argparse
import requests


def get_api_config():
    """Load API config from environment variables."""
    api_url = os.environ.get("AI_API_URL")
    api_key = os.environ.get("AI_API_KEY")
    model = os.environ.get("AI_MODEL", "gpt-4o-mini")

    if not api_url or not api_key:
        sys.exit("Set AI_API_URL and AI_API_KEY environment variables.")

    return api_url, api_key, model


def read_markdown(filepath):
    """Read markdown file content."""
    if not os.path.exists(filepath):
        sys.exit(f"File not found: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def summarize(content, api_url, api_key, model, max_words=100):
    """Send content to AI API for summarization."""
    resp = requests.post(
        f"{api_url}/chat/completions",
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        json={
            "model": model,
            "messages": [
                {"role": "system", "content": f"Summarize the following markdown content in {max_words} words or less. Be concise and capture key points."},
                {"role": "user", "content": content[:8000]},
            ],
            "temperature": 0.3,
        },
        timeout=30,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


def main():
    parser = argparse.ArgumentParser(description="Summarize markdown files using AI")
    parser.add_argument("files", nargs="+", help="Markdown files to summarize")
    parser.add_argument("--max-words", type=int, default=100, help="Max words per summary")
    parser.add_argument("--output", "-o", help="Output file (default: stdout)")
    args = parser.parse_args()

    api_url, api_key, model = get_api_config()
    results = []

    for filepath in args.files:
        print(f"Summarizing: {filepath}", file=sys.stderr)
        content = read_markdown(filepath)
        summary = summarize(content, api_url, api_key, model, args.max_words)
        results.append(f"## {os.path.basename(filepath)}\n\n{summary}\n")

    output = "\n".join(results)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Saved to {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
