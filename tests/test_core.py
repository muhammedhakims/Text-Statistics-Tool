import pytest

from text_stats.core import analyze_text, analyze_file


def test_normal_text_statistics():
    result = analyze_text("Cat dog cat")
    assert result["word_count"] == 3
    assert result["top_words"] == [("cat", 2), ("dog", 1)]
    assert result["average_word_length"] == 3.0


def test_top_n_limits_results():
    result = analyze_text("red blue green red", top_n=2)
    assert len(result["top_words"]) == 2
    assert result["top_words"][0] == ("red", 2)


def test_empty_text_is_rejected():
    with pytest.raises(ValueError, match="empty"):
        analyze_text("   ")


def test_invalid_top_n_is_rejected():
    with pytest.raises(ValueError, match="positive"):
        analyze_text("hello", top_n=0)


def test_missing_file_is_rejected(tmp_path):
    with pytest.raises(FileNotFoundError, match="File not found"):
        analyze_file(tmp_path / "missing.txt")


def test_empty_file_is_rejected(tmp_path):
    path = tmp_path / "empty.txt"
    path.write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="empty"):
        analyze_file(path)


def test_file_analysis(tmp_path):
    path = tmp_path / "sample.txt"
    path.write_text("One fish two fish", encoding="utf-8")
    result = analyze_file(path)
    assert result["word_count"] == 4
    assert result["top_words"][0] == ("fish", 2)
