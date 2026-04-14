from __future__ import annotations

from pathlib import Path
import re


LOG_LINE_PATTERN = re.compile(
    r"^(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"(?P<level>\S+) "
    r"(?P<module>\S+) "
    r"(?P<message>.+)$"
)


def parse_log_line(line: str) -> dict[str, str]:
    """Parse a single log line into a structured dictionary."""
    match = LOG_LINE_PATTERN.match(line.strip())
    if not match:
        raise ValueError(f"Invalid log line: {line.rstrip()}")
    return match.groupdict()


def parse_log_file(file_path: str | Path = None) -> list[dict[str, str]]:
    """Read a log file and return parsed dictionaries for each non-empty line."""
    if file_path is None:
        file_path = Path(__file__).parents[2] / "log.txt"
    path = Path(file_path)
    parsed_lines: list[dict[str, str]] = []

    with path.open("r", encoding="utf-8") as handle:
        for raw_line in handle:
            if raw_line.strip():
                parsed_lines.append(parse_log_line(raw_line))

    return parsed_lines


if __name__ == "__main__":
    for item in parse_log_file():
        print(item)
