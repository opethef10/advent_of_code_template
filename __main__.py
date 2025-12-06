#!/usr/bin/env python

"""
This script serves as the entry point for executing Advent of Code solutions.
It supports running solutions for specific years and days, with options to use
example input for testing or to create new day files for new puzzles.

"""

import argparse

from utils import create_day, get_module, get_input_path


def parse_args() -> argparse.Namespace:
    """
    Usage:
        python __main__.py <year> <day> [--example] [--add]

    Arguments:
        year: The year of the puzzle (integer, e.g., 2024)
        day: The day of the puzzle (integer, e.g., 1)
        --example: Flag to use example input instead of the actual puzzle input
        --add: Flag to create new code and input files for the specified day
    """
    parser = argparse.ArgumentParser(description="Run Advent of Code solution")
    parser.add_argument("year", type=int, help="Year of the puzzle")
    parser.add_argument("day", type=int, help="Day of the puzzle")
    parser.add_argument(
        "-e", "--example", action="store_true", help="Use example input"
    )
    parser.add_argument(
        "-a", "--add", action="store_true", help="Create new day files"
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    if args.add:
        create_day(args.year, args.day)
    else:
        input_file_path = get_input_path(args.year, args.day, args.example)
        text = input_file_path.read_text()
        lines = text.splitlines()

        module = get_module(args.year, args.day)
        print(module.part1(lines, text))
        print(module.part2(lines, text))
