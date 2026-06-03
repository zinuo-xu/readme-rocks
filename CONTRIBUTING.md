# Contributing to readme-rocks

Thank you for your interest in contributing to readme-rocks! We welcome contributions from everyone.

## Getting Started

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/your-username/readme-rocks.git
   ```
3. Set up the development environment:
   ```bash
   cd readme-rocks
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -e ".[dev]"
   ```

## Development

### Code style

This project follows PEP 8 with a 120-character line limit. We recommend using `black` for formatting:

```bash
pip install black
black src/ tests/ --line-length=120
```

### Running tests

```bash
pytest -v
pytest --cov=src/readme_rocks --cov-report=term-missing
```

### Adding a new check

1. Create a new file in `src/readme_rocks/checks/`
2. Implement a class extending `BaseCheck` with `name`, `description`, `max_points`, and a `run()` method
3. Register your check in `scorer.py`'s `get_default_checks()` function
4. Add tests in `tests/test_checks.py`

## Pull Request Process

1. Ensure all tests pass and coverage does not decrease
2. Update the CHANGELOG.md with a description of your changes
3. Update documentation if you're adding or changing features
4. Your PR will be reviewed by maintainers

## Code of Conduct

Please note that this project adheres to a [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you agree to uphold this code.

## Questions?

Open an issue or start a discussion — we're happy to help!
