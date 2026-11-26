# Text Statistics Tool

A small command-line Python tool that reports word count, the most common words and average word length for a UTF-8 text file.

## Project structure

```text
Text_Statistics_Tool/
├── src/
│   └── text_stats/
│       ├── __init__.py
│       ├── core.py
│       └── cli.py
├── tests/
│   └── test_core.py
├── .gitignore
├── requirements.txt
├── env_check.py
├── main.py
├── sample.txt
├── AI_ASSIST_LOG.md
└── README.md
```

## Requirements

- Python 3.10 or newer
- pip

The application uses only the Python standard library. `pytest==8.3.5` is pinned for running tests.

## Setup on Windows

Open Command Prompt in the project folder and run:

```cmd
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python env_check.py
```

## Run the tool

```cmd
set PYTHONPATH=src
python main.py sample.txt
```

Show more or fewer frequent words:

```cmd
python main.py sample.txt --top 3
```

You can also use a full or relative path:

```cmd
python main.py "C:\\path\\to\\notes.txt" --top 10
```

## Sample output

For the included `sample.txt`:

```text
Word count: 13
Average word length: 5.0
Top words:
  python: 2
  makes: 1
  it: 1
  easier: 1
  to: 1
```

The order of equally frequent words follows their first appearance in the text.

## Run tests

With the virtual environment active:

```cmd
set PYTHONPATH=src
python -m pytest -q
```

The test suite covers normal input, top-N behaviour, empty text, invalid top-N, missing files, empty files and file analysis.

## Input rules

- Input must be a readable UTF-8 text file.
- Empty or whitespace-only files are rejected.
- `--top` must be a positive integer.
- Words are case-insensitive; punctuation is not counted as part of a word. Apostrophes inside words are retained.

## AI assistant and responsible use

See [AI_ASSIST_LOG.md](AI_ASSIST_LOG.md) for prompts, generated suggestions, human changes and verification steps. Do not paste secrets or private customer data into an AI assistant. Review generated code and verify it with tests.

## Limitations

This is a simple whitespace/punctuation-based text analyzer, not a language-aware tokenizer. It does not perform stemming, language detection or semantic analysis.
