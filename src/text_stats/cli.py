import argparse
import sys

from text_stats.core import analyze_file


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Count words, show the most common words and calculate average word length."
    )
    parser.add_argument("file", help="Path to a UTF-8 text file")
    parser.add_argument("--top", type=int, default=5, help="Number of top words to show (default: 5)")
    args = parser.parse_args(argv)

    if args.top < 1:
        parser.error("--top must be a positive integer")

    try:
        result = analyze_file(args.file, args.top)
    except (FileNotFoundError, ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Word count: {result['word_count']}")
    print(f"Average word length: {result['average_word_length']}")
    print("Top words:")
    for word, count in result["top_words"]:
        print(f"  {word}: {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
