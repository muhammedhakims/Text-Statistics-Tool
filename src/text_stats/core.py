import re
from collections import Counter
from pathlib import Path


def analyze_text(text, top_n=5):
    if not isinstance(text, str):
        raise TypeError("Text must be a string.")
    if not text.strip():
        raise ValueError("Input text is empty.")
    if not isinstance(top_n, int) or top_n < 1:
        raise ValueError("top_n must be a positive integer.")

    words = re.findall(r"\b[\w']+\b", text.lower())
    if not words:
        raise ValueError("No words found in the input.")

    counts = Counter(words)
    return {
        "word_count": len(words),
        "top_words": counts.most_common(top_n),
        "average_word_length": round(sum(map(len, words)) / len(words), 2),
    }


def analyze_file(file_path, top_n=5):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if not path.is_file():
        raise ValueError(f"Not a file: {path}")
    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError("File must be UTF-8 text.") from exc
    if not content.strip():
        raise ValueError(f"File is empty: {path}")
    return analyze_text(content, top_n)
