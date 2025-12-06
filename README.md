# Advent of Code Python Template 🎄

This is a Python template repository for [Advent of Code](https://adventofcode.com), an annual programming event featuring fun and challenging puzzles released daily from December 1st to 25th. Use this template to organize and run your Advent of Code solutions.

## Getting Started

1. **Clone this Repository**: Start with this template to set up your Advent of Code workspace.

2. **Set Up Your Environment**: Ensure you have Python installed.

## Repository Structure

- Each year has its own directory (e.g., `year2025/`), which is a Python package.
- Within each year:
  - Solutions are organized as `dayXX.py` files, where `XX` corresponds to the day of the puzzle (e.g., `day01.py`).
  - Inputs are stored in subdirectories:
    - `inputs/dayXX.txt` for actual puzzle inputs.
    - `example_inputs/dayXX.txt` for example inputs provided in the challenge description.
- `template.py`: A template file for new day solutions.
- `utils.py`: Helper functions for common tasks, such as reading inputs and parsing data.
- `__main__.py`: The entry point script to run solutions.

## Usage

### Running Solutions

To run a solution for a specific year and day:

```bash
python __main__.py <year> <day>
```

For example, to run the solution for December 1st, 2025:

```bash
python __main__.py 2025 1
```

Use the `--example` flag to run with example input instead of real input:

```bash
python __main__.py 2025 1 --example
```

### Creating New Days

To create files for a new day (solution file, input files, and example input files):

```bash
python __main__.py --add <year> <day>
```

This will:

- Copy `template.py` to `year{year}/day{day:02d}.py`
- Create empty input files at `year{year}/inputs/day{day:02d}.txt` and `year{year}/example_inputs/day{day:02d}.txt`

### Adding Inputs

1. Visit the [Advent of Code website](https://adventofcode.com) and log in.
2. Navigate to the puzzle for the desired year and day.
3. Copy your personal input and paste it into `year{year}/inputs/day{day:02d}.txt`.
4. Copy any example input from the puzzle description and paste it into `year{year}/example_inputs/day{day:02d}.txt`.

**Note**: Input files are `.gitignore`-protected and not included in the repository to comply with Advent of Code's [Terms of Service](https://adventofcode.com/2025/about). Never commit your personal inputs.

## Goals

- Practice Python programming.
- Tackle challenging and creative coding problems.
- Celebrate the holiday season with some coding fun!

Feel free to customize the template to fit your needs. Happy coding! 🎅✨
