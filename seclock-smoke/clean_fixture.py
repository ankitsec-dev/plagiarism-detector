def count_nonempty_lines(text: str) -> int:
    """Count lines containing at least one non-whitespace character."""
    return sum(1 for line in text.splitlines() if line.strip())
