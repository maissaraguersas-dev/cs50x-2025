# Problem Set 6 — DNA (Python), CS50x 2025
# Identifies a person from a DNA sequence by STR counts.

import csv
import sys


def main():
    # Check for command-line usage
    if len(sys.argv) != 3:
        print("Usage: python dna.py data.csv sequence.txt", file=sys.stderr)
        sys.exit(1)

    database_path, sequence_path = sys.argv[1], sys.argv[2]

    # Read database file into a variable
    with open(database_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        people = list(reader)

    # Read DNA sequence file into a variable
    with open(sequence_path, encoding="utf-8") as f:
        sequence = f.read().strip()

    # STRs are every column except "name"
    strs = [k for k in people[0].keys() if k != "name"]

    # Find the longest match of each STR in the DNA sequence
    counts = {s: longest_match(sequence, s) for s in strs}

    # Check database for matching profiles
    for person in people:
        if all(int(person[s]) == counts[s] for s in strs):
            print(person["name"])
            return

    print("No match")


def longest_match(sequence, subsequence):
    """Returns length of the longest run of subsequence in sequence.

    Tries every starting position: at each i, counts the tandem run that
    begins there (advancing j by the STR length), then moves on by one —
    never skipping positions, so a longer run starting mid-pattern is
    always found (e.g. overlapping periodic STRs like ATA in ATATATA...).
    """
    longest = 0
    sub_len = len(subsequence)
    seq_len = len(sequence)
    i = 0
    while i < seq_len:
        # Count the tandem run beginning at position i
        count = 0
        j = i
        while j < seq_len:
            if sequence[j:j + sub_len] == subsequence:
                count += 1
                j += sub_len
            else:
                break
        longest = max(longest, count)
        i += 1
    return longest


if __name__ == "__main__":
    main()
