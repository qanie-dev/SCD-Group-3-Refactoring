# SCD Group 3 - Tennis Refactoring

## Project Description

This project is part of the Software Construction and Development (SCD) assignment.

Our group selected the Tennis Refactoring project from the Kode-Rex/tddbuddy-reference-katas repository.

The purpose of this project is to improve the internal design and readability of the existing Python tennis scoring code while preserving its original behavior.

We applied refactoring techniques such as Extract Method, Replace Magic Numbers with Symbolic Constants, Simplify Conditional Logic, and Introduce Named Constants.

We used characterization tests to verify that the scoring behavior remains unchanged after each refactoring.

## Technologies Used

- Python
- Pytest
- Git
- GitHub

## Project Structure

```text
SCD-Group-3-Refactoring/
│
├── docs/
│   ├── baseline-analysis.md
│   └── design-model.md
│   └── design-model.md
├── tennis-refactoring/
│   └── python/
│       ├── src/
│       │   └── tennis_refactoring/
│       │       ├── __init__.py
│       │       └── tennis_scorer.py
│       │
│       ├── tests/
│       │   └── test_tennis_scorer.py
│       │
│       └── pyproject.toml
│
└── README.md
```

## Requirements

- Python 3.8 or later
- Pytest

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/qanie-dev/SCD-Group-3-Refactoring.git
```

2. Open the Python project directory:

```bash
cd SCD-Group-3-Refactoring/tennis-refactoring/python
```

3. Install the project and test dependencies:

```bash
python -m pip install -e ".[test]"
```

## Running the Tests

Run the following command from the Python project directory:

```bash
python -m pytest
```

The characterization tests verify that the tennis scoring functionality produces the expected results.

## Refactoring Summary

1. Extracted separate scoring methods to improve readability.
2. Replaced magic numbers with meaningful symbolic constants.
3. Simplified endgame scoring conditions.
4. Introduced a named constant for tennis point names.
5. Introduced the TennisScorer class to organize scoring behavior.

All 19 characterization tests pass after the refactorings and additional test improvements.

## Git Workflow

We used the following branches:

- `main` – stable project version.
- `develop` – integration branch.
- `feature/*` – separate branches for individual refactoring tasks.

Each refactoring was submitted through a Pull Request and merged into `develop`.

## Group Members

| No. | Member Name   | Roll Number   |
| --- |     ---       |     ---       |
| 1   | Laiba Amin    | SWEN241101034 |
| 2   | Maryam Javed  | SWEN241101013 |
| 3   | Aneeqa Fatima | SWEN241101046 |
| 4   | Amara Mazari  | SWEN241101033 |

## Repository

[GitHub Repository](https://github.com/qanie-dev/SCD-Group-3-Refactoring)

## Changelog

### Version 1.0.0

- Added baseline code-smell analysis.
- Added before and after UML design documentation.
- Applied five refactoring techniques to improve the tennis scoring implementation.
- Introduced the `TennisScorer` class.
- Added and expanded characterization tests to 19 test cases.
- Verified that all 19 tests pass.
- Managed refactoring tasks through feature branches and Pull Requests.

