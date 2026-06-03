# readme-rocks

> Analyze, score, and generate stellar GitHub READMEs.

<p align="center">
  <img src="https://img.shields.io/badge/python-3.11%2B-blue" alt="Python Version">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/version-0.1.0-blueviolet" alt="Version">
  <img src="https://img.shields.io/github/actions/workflow/status/zinuo-xu/readme-rocks/ci.yml?branch=main" alt="CI Status">
  <img src="https://img.shields.io/github/actions/workflow/status/zinuo-xu/readme-rocks/readme-score.yml?branch=main&label=readme-score" alt="README Score">
</p>

readme-rocks is a comprehensive README quality analyzer for GitHub projects. It evaluates your README against 15 quality checks across 7 categories, producing a 100-point score with a letter grade (A-F) and actionable improvement suggestions.

## Table of Contents

- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Score Breakdown](#score-breakdown)
- [GitHub Action](#github-action)
- [Templates](#templates)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Scoring Engine** — 15 weighted checks across 7 categories for a 100-point score
- **Rich Reports** — Beautiful terminal output with letter grades and progress bars
- **Actionable Suggestions** — Get specific recommendations for improvement
- **GitHub Action** — Automate README scoring in your CI/CD pipeline
- **Template Generator** — Scaffold high-quality READMEs for new projects
- **JSON Output** — Integrate with tools and dashboards
- **Self-Dogfooding** — We score our own README with every commit!

## Installation

```bash
pip install readme-rocks
```

Or install from source:

```bash
git clone https://github.com/zinuo-xu/readme-rocks.git
cd readme-rocks
pip install -e .
```

## Usage

### CLI Commands

readme-rocks provides three main commands:

#### `score` — Analyze and score a README

```bash
# Score a README file
readme-rocks score README.md

# Verbose output with detailed check breakdown
readme-rocks score README.md --verbose

# JSON output for programmatic use
readme-rocks score README.md --json
```

#### `suggest` — Get improvement suggestions

```bash
readme-rocks suggest README.md
```

#### `generate` — Create a new README template

```bash
readme-rocks generate --name "My Project" --description "A great project" --owner myuser --repo my-repo -o README.md
```

### Programmatic Usage

```python
from readme_rocks.scorer import score_readme

with open("README.md") as f:
    report = score_readme(f.read())

print(f"Score: {report.total_score}/100")
print(f"Grade: {report.letter_grade}")

for result in report.results:
    status = "PASS" if result.passed else "FAIL"
    print(f"  [{status}] {result.name}: {result.score}/{result.max_points}")
```

## Score Breakdown

| Category | Points | What We Check |
|----------|--------|---------------|
| Essentials | 25 | Title, description, badges |
| Quickstart | 20 | Installation instructions, usage examples |
| Documentation | 20 | API docs, code examples |
| Community | 15 | Contributing, license, code of conduct |
| Visuals | 10 | Screenshots, logo, formatting |
| Structure | 5 | Table of contents, section organization |
| Freshness | 5 | Recent activity indicators |

### Letter Grades

| Grade | Score Range | Meaning |
|-------|-------------|---------|
| A | 90-100 | Excellent — ready for prime time |
| B | 80-89 | Great — a few minor improvements |
| C | 65-79 | Good — needs some attention |
| D | 50-64 | Fair — several areas need work |
| F | 0-49 | Poor — needs significant improvement |

## GitHub Action

Add automated README scoring to your repository:

```yaml
name: README Score
on: [push, pull_request]
jobs:
  readme-score:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: zinuo-xu/readme-rocks@main
        with:
          readme-path: README.md
          fail-below: C
```

This action will:

- Score your README on every push and PR
- Fail the workflow if the score falls below a configurable minimum
- Comment the score on PRs for visibility

## Templates

Generate a professional README template for your new project:

```bash
readme-rocks generate \
  --name "My CLI Tool" \
  --description "A fast command-line utility for parsing JSON" \
  --owner myuser \
  --repo my-cli-tool \
  --output README.md
```

This creates a fully-structured README with installation, usage, API reference, and community sections.

## Project Score

As a self-dogfooding project, we score our own README with every commit:

![README Score](https://img.shields.io/github/actions/workflow/status/zinuo-xu/readme-rocks/readme-score.yml?branch=main&label=README%20Score)

Our goal is to maintain an A grade.

## Contributing

Contributions are welcome! Please read our [contributing guidelines](CONTRIBUTING.md) to get started.

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
