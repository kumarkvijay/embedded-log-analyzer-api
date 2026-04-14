from pathlib import Path
import unittest

from src.parser import parse_log_file, parse_log_line


class ParserTests(unittest.TestCase):
    def test_parse_log_line(self) -> None:
        parsed = parse_log_line(
            "2026-04-01 10:15:31 ERROR MOTOR Motor start failure code=E42"
        )

        self.assertEqual(
            parsed,
            {
                "timestamp": "2026-04-01 10:15:31",
                "level": "ERROR",
                "module": "MOTOR",
                "message": "Motor start failure code=E42",
            },
        )

    def test_parse_log_file(self) -> None:
        sample_path = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "samples"
            / "sample_log.txt"
        )

        parsed = parse_log_file(sample_path)

        self.assertEqual(len(parsed), 4)
        self.assertEqual(parsed[0]["module"], "COMMS")
        self.assertEqual(parsed[-1]["message"], "Recovery attempt started")


if __name__ == "__main__":
    unittest.main()
