"""Tests for the scoring engine."""

from readme_rocks.scorer import letter_grade, score_readme


def test_letter_grade_a():
    assert letter_grade(95) == "A"
    assert letter_grade(90) == "A"


def test_letter_grade_b():
    assert letter_grade(85) == "B"
    assert letter_grade(80) == "B"


def test_letter_grade_c():
    assert letter_grade(75) == "C"
    assert letter_grade(65) == "C"


def test_letter_grade_d():
    assert letter_grade(60) == "D"
    assert letter_grade(50) == "D"


def test_letter_grade_f():
    assert letter_grade(40) == "F"
    assert letter_grade(0) == "F"


def test_score_readme_empty():
    """Empty content should score F."""
    report = score_readme("")
    assert report.total_score < 50
    assert report.letter_grade == "F"


def test_score_readme_full():
    """A comprehensive README should score well."""
    content = """# My Project

A wonderful project that does amazing things.

[![CI](https://img.shields.io/github/actions/workflow/status/user/project/ci.yml)](https://github.com)
[![License](https://img.shields.io/badge/license-MIT-green)](https://opensource.org)
[![Version](https://img.shields.io/badge/version-1.0.0-blue)](https://github.com)
[![Python](https://img.shields.io/badge/python-3.11-blue)](https://python.org)

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [API](#api)
- [Contributing](#contributing)
- [License](#license)

## Installation

Install using pip:

```bash
pip install my-project
```

## Usage

Here's how to use it:

```python
import my_project
my_project.run()
```

```python
# Another example
result = my_project.process()
print(result)
```

## API

### run()

Starts the application.

- **Parameters:** config (dict) — Configuration options.
- **Returns:** int — Exit code.

### process()

Processes input data.

- **Parameters:** data (str) — Input data to process.
- **Returns:** Result object.

## Contributing

We welcome contributions! Please see our contributing guide.

## License

MIT License

## Code of Conduct

We follow the Contributor Covenant.

---

Last updated: January 2026. Version 1.0.0
"""
    report = score_readme(content)
    assert report.total_score >= 60, f"Expected >= 60, got {report.total_score}"
    assert report.letter_grade in ("A", "B", "C")


def test_score_readme_has_results():
    """Report should contain individual check results."""
    content = "# Test\n\nA simple description for testing.\n"
    report = score_readme(content)
    assert len(report.results) > 0
    assert report.breakdown_by_category is not None


def test_score_readme_with_missing_elements():
    """README missing key elements should score lower."""
    minimal = "# Bare Minimum"
    report = score_readme(minimal)
    assert report.total_score < 30
    # Most checks should fail
    failed = sum(1 for r in report.results if not r.passed)
    total = len(report.results)
    assert failed > total / 2, f"Expected most checks to fail, got {failed}/{total} failed"
