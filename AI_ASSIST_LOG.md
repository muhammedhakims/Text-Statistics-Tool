# AI Assistant Use Log

This project was developed with help from ChatGPT, an AI coding assistant. The prompts below are representative of the prompts used during development.

## Prompt 1 — Project structure and core logic

**Prompt:** "Create a small Python text-statistics tool with a package under `src`, a command-line entry point, and functions for word count, top words and average word length."

**What it produced:** A proposed package structure and a first implementation using Python's regular expressions and `collections.Counter`.

**What I changed or rejected, and why:** I kept the standard-library approach so the tool does not need a large runtime dependency. I made the average word length use the same tokenization as the word count so the measures are consistent.

**How I verified it:** Ran the tool against `sample.txt` and checked the displayed count, top words and average length.

## Prompt 2 — Input validation and command-line interface

**Prompt:** "Add an argparse CLI with a --top option and useful errors for missing files, empty files and invalid values."

**What it produced:** An argparse interface and file-reading logic with validation.

**What I changed or rejected, and why:** I kept error handling in the CLI so errors are readable to a user, while the core functions raise clear exceptions that tests can check. I also reject whitespace-only files and non-positive `--top` values.

**How I verified it:** Tried a valid file, a nonexistent path, an empty file and `--top 0`.

## Prompt 3 — Automated tests and reproducible setup

**Prompt:** "Write pytest tests for normal text, top-N behaviour, empty input, invalid top-N, missing files and empty files. Include setup instructions for a clean Windows computer."

**What it produced:** Test cases and a setup guide.

**What I changed or rejected, and why:** I used pytest's `tmp_path` fixture instead of relying on files in a developer's Downloads folder. This makes file tests isolated and repeatable. I pinned pytest in `requirements.txt`.

**How I verified it:** Created a fresh virtual environment, installed `requirements.txt`, ran `python env_check.py`, and ran `python -m pytest -q`.

## Responsible use

I would never paste passwords, API keys, private keys, access tokens, personal information, confidential business documents or identifiable customer data into an AI assistant. I review generated code, check edge cases, run tests, inspect dependencies and verify that the behaviour matches the requirements before using it. AI-generated output is a draft, not proof that software is correct.
