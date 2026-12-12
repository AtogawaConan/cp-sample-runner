from pathlib import Path

import pytest

from language_runner import detect_language


@pytest.mark.parametrize(("filename", "language"), [
    ("main.c", "c"), ("main.cpp", "cpp"), ("main.py", "python"),
    ("main.js", "javascript"), ("Main.java", "java"),
    ("main.rs", "rust"), ("main.go", "go"),
    ("Program.cs", "csharp"), ("Main.kt", "kotlin"),
    ("main.rb", "ruby"), ("main.swift", "swift"),
])
def test_detect_language(filename, language):
    assert detect_language(Path(filename)) == language


def test_explicit_language_overrides_extension():
    assert detect_language(Path("solution.txt"), "python") == "python"


def test_unknown_language_is_rejected():
    with pytest.raises(RuntimeError):
        detect_language(Path("main.py"), "brainfuck")
