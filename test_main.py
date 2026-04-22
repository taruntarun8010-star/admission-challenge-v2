"""Unit tests for Admission Challenge V2 solution."""

from __future__ import annotations

import io
import unittest
from unittest.mock import patch

import main


class TestAdmissionChallengeV2(unittest.TestCase):
    """Test suite for parsing and challenge result generation."""

    def test_basic_cases(self) -> None:
        input_data = "2\n4 1 2 3 4\n3 1 -1 2\n"
        self.assertEqual(main.solve(input_data), "30\n5")

    def test_invalid_tokens_are_zero(self) -> None:
        input_data = "1\n5 1 a 2 b -3\n"
        self.assertEqual(main.solve(input_data), "5")

    def test_negative_count_becomes_zero(self) -> None:
        input_data = "1\n-3 1 2 3\n"
        self.assertEqual(main.solve(input_data), "0")

    def test_missing_values_are_treated_as_zero(self) -> None:
        input_data = "1\n4 3\n"
        self.assertEqual(main.solve(input_data), "9")

    def test_empty_or_invalid_case_count(self) -> None:
        self.assertEqual(main.solve(""), "")
        self.assertEqual(main.solve("0\n"), "")
        self.assertEqual(main.solve("abc\n"), "")

    def test_main_reads_stdin_and_writes_stdout(self) -> None:
        with patch("sys.stdin", io.StringIO("1\n3 1 2 3\n")), patch("sys.stdout", new_callable=io.StringIO) as fake_out:
            main.main()
            self.assertEqual(fake_out.getvalue(), "14")


if __name__ == "__main__":
    unittest.main()
