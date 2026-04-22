"""Admission Challenge V2 solution.

This module reads multiple test cases from standard input.
For each test case, it computes the sum of squares of positive integers.
Invalid or missing integers are treated as 0 to keep the parser resilient.
"""

from __future__ import annotations

import sys
from typing import List


def parse_int(value: str) -> int:
    """Safely parse an integer.

    Args:
        value: Token to convert to int.

    Returns:
        Parsed integer value. Returns 0 when parsing fails.
    """
    try:
        return int(value)
    except ValueError:
        return 0


def sum_positive_squares(tokens: List[str], start_index: int, count: int) -> tuple[int, int]:
    """Compute sum of squares of positive values for one test case.

    Args:
        tokens: Flat list of all input tokens.
        start_index: Index where values for this case begin.
        count: Number of values expected for this case.

    Returns:
        A tuple of (sum_of_squares, next_index).
        Missing tokens are treated as 0 and still consume a slot.
    """
    total = 0
    index = start_index

    for _ in range(max(count, 0)):
        if index < len(tokens):
            value = parse_int(tokens[index])
            index += 1
        else:
            value = 0

        if value > 0:
            total += value * value

    return total, index


def process_cases(tokens: List[str]) -> List[str]:
    """Process all test cases and return per-case results.

    Args:
        tokens: Tokenized input where the first token is case count.

    Returns:
        A list of stringified totals, one per test case.
    """
    if not tokens:
        return []

    total_cases = parse_int(tokens[0])
    if total_cases <= 0:
        return []

    outputs: List[str] = []
    index = 1

    for _ in range(total_cases):
        if index >= len(tokens):
            outputs.append("0")
            continue

        count = parse_int(tokens[index])
        index += 1

        total, index = sum_positive_squares(tokens, index, count)
        outputs.append(str(total))

    return outputs


def solve(input_data: str) -> str:
    """Solve the challenge for raw input text.

    Args:
        input_data: Complete stdin content as a string.

    Returns:
        Newline-separated output for all cases.
    """
    tokens = input_data.split()
    return "\n".join(process_cases(tokens))


def main() -> None:
    """Entry point for CLI execution."""
    input_data = sys.stdin.read()
    if not input_data:
        return

    output = solve(input_data)
    if output:
        sys.stdout.write(output)


if __name__ == "__main__":
    main()
