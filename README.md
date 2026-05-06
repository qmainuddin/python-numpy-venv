# Statistical Analysis Project

A lightweight Python project for basic statistical analysis, including descriptive statistics and inferential testing. The repository demonstrates how to compute means, variances, and independent two-sample t-tests on sample data.

## Project Structure

- `main.py` - Example script that loads sample data and computes statistics.
- `data/sample_data.csv` - Sample dataset used by `main.py`.
- `stats/` - Package containing the statistical model implementations.
  - `base.py` - Abstract base class for statistical methods.
  - `descriptive.py` - Descriptive statistics implementations (`Mean`, `Variance`).
  - `inferential.py` - Inferential statistics implementation (`TTest`).
- `tests/` - Unit tests for the statistical components.

## Requirements

- Python 3.8+
- `numpy`
- `pandas`
- `scipy`

These dependencies are listed in `requirements.txt`.

## Setup

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install the required packages:

```bash
pip install -r requirements.txt
```

## Run the Example

From the project root directory, run:

```bash
python main.py
```

This script reads `data/sample_data.csv`, calculates the mean and variance for group A, and performs an independent two-sample t-test between groups A and B.

## Run Tests

Use Python's `unittest` runner from the repository root:

```bash
python -m unittest discover -s tests
```

Or run individual test modules:

```bash
python -m unittest tests.test_descriptive
python -m unittest tests.test_inferential
```

## Notes

- `Mean` uses NumPy's average to compute the central tendency.
- `Variance` computes sample variance with Bessel's correction (`ddof=1`).
- `TTest` wraps SciPy's `ttest_ind` for a two-sample independent t-test.

## Contribution

If you want to extend this project, consider adding more statistical methods, better data validation, or support for grouped summary reports.
