"""
Author: Kushalitha Maduranga
"""
"""
Generates all unique lotto lines from the given lotto and powerball numbers.
Each line consists of `lotto_size` sorted lotto numbers and 1 powerball number.
The result is a generator yielding sorted tuples (main_numbers, powerball).
Input numbers are deduplicated and sorted.
"""
import itertools
from typing import List, Tuple, Iterable, Optional

def generate_lotto_lines(
    lotto_numbers: List[int],
    powerball_numbers: List[int],
    lotto_size: int = 6
) -> Iterable[Tuple[Tuple[int, ...], int]]:
    lotto_numbers = sorted(set(lotto_numbers))
    powerball_numbers = sorted(set(powerball_numbers))
    for combo in itertools.combinations(lotto_numbers, lotto_size):
        for pb in powerball_numbers:
            yield (combo, pb)

def get_sorted_lotto_lines(
    lotto_numbers: List[int],
    powerball_numbers: List[int],
    lotto_size: int = 6
) -> List[Tuple[Tuple[int, ...], int]]:
    """
    Returns all unique lotto lines as a sorted list.
    """
    return sorted(generate_lotto_lines(lotto_numbers, powerball_numbers, lotto_size))

def print_lotto_lines(
    lotto_lines: Iterable[Tuple[Tuple[int, ...], int]],
    start_index: int = 1
) -> None:
    """
    Prints lotto lines in a readable format.
    """
    for idx, (numbers, pb) in enumerate(lotto_lines, start=start_index):
        print(f"Line {idx}: {list(numbers)} + PB: [{pb}]")

def write_lotto_lines_to_file(
    lotto_lines: Iterable[Tuple[Tuple[int, ...], int]],
    filename: str,
    start_index: int = 1
) -> None:
    """
    Writes lotto lines to a file in a readable format.
    """
    with open(filename, 'w') as f:
        for idx, (numbers, pb) in enumerate(lotto_lines, start=start_index):
            f.write(f"Line {idx}: {list(numbers)} + PB: [{pb}]\n")

if __name__ == "__main__":
    # Example input: replace these with your own numbers
    lotto_numbers = [1, 4, 5, 6, 9, 10, 12, 14, 16, 18, 23, 28, 32, 33]
    powerball_numbers = [1, 2, 6, 8]
    lotto_size = 6  # Change this if your lotto uses a different number of main numbers

    # Generate all possible unique lines (sorted)
    lines = get_sorted_lotto_lines(lotto_numbers, powerball_numbers, lotto_size)

    # Print results to console
    print_lotto_lines(lines)
