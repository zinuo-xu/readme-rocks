"""Tests for individual README quality checks."""

from readme_rocks.checks.base import (
    CheckResult,
    get_headings,
    find_section_content,
    count_code_blocks,
    find_toc,
)
from readme_rocks.checks.essentials import TitleCheck, DescriptionCheck, BadgesCheck
from readme_rocks.checks.quickstart import InstallCheck, QuickStartCheck
from readme_rocks.checks.community import ContributingCheck, LicenseCheck, CodeOfConductCheck
from readme_rocks.checks.visuals import ScreenshotsCheck, LogoCheck, FormattingCheck
from readme_rocks.checks.structure import TocCheck, SectionOrganizationCheck
from readme_rocks.checks.freshness import FreshnessCheck
from readme_rocks.parser import parse_markdown


def _run_check(check, content):
    tokens, md = parse_markdown(content)
    return check.run(content, tokens, md)


SAMPLE_README = """# My Awesome Project

This is a fantastic project that solves real problems. It's written in Python and
designed for developers who want to build better tools.

[![CI](https://img.shields.io/github/actions/workflow/status/user/project/ci.yml)](https://github.com)
[![License](https://img.shields.io/badge/license-MIT-green)](https://opensource.org)
[![Version](https://img.shields.io/badge/version-1.0.0-blue)](https://github.com)

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Contributing](#contributing)

## Installation

```bash
pip install my-project
```

## Usage

```python
import my_project
my_project.run()
```

## Contributing

We love contributions! Please read our guidelines.

## License

MIT License. See LICENSE file.

## Code of Conduct

Please follow our code of conduct.

Last updated: 2026
"""


def test_title_check_valid():
    result = _run_check(TitleCheck(), "# Great Project\n\nDescription here.")
    assert result.passed
    assert result.score == 10


def test_title_check_missing():
    result = _run_check(TitleCheck(), "No heading here. Just text.")
    assert not result.passed
    assert result.score == 0


def test_description_check_valid():
    result = _run_check(DescriptionCheck(), SAMPLE_README)
    assert result.score == 5


def test_description_check_missing():
    result = _run_check(DescriptionCheck(), "# Title\n\n## Section\n\nContent.")
    assert result.score < 5


def test_badges_check_multiple():
    content = """# Project
[![CI](https://img.shields.io/github/actions/workflow/ci.yml)](https://github.com)
[![License](https://img.shields.io/badge/license-MIT-green)](https://opensource.org)
[![Version](https://img.shields.io/badge/version-1.0.0-blue)](https://github.com)
"""
    result = _run_check(BadgesCheck(), content)
    assert result.passed
    assert result.score >= 7


def test_badges_check_none():
    result = _run_check(BadgesCheck(), "# Project\n\nJust text.")
    assert not result.passed
    assert result.score == 0


def test_install_check_valid():
    result = _run_check(InstallCheck(), SAMPLE_README)
    assert result.passed


def test_quickstart_check_valid():
    result = _run_check(QuickStartCheck(), SAMPLE_README)
    assert result.score >= 7


def test_contributing_check_valid():
    result = _run_check(ContributingCheck(), SAMPLE_README)
    assert result.passed
    assert result.score >= 3


def test_license_check_valid():
    result = _run_check(LicenseCheck(), SAMPLE_README)
    assert result.passed


def test_code_of_conduct_check_valid():
    result = _run_check(CodeOfConductCheck(), SAMPLE_README)
    assert result.passed
    assert result.score >= 3


def test_screenshots_check_missing():
    result = _run_check(ScreenshotsCheck(), "# Project\n\nJust text.")
    assert not result.passed


def test_logo_check_missing():
    result = _run_check(LogoCheck(), "# Project\n\nText only.")
    assert not result.passed


def test_toc_check_valid():
    content = """# Project

## Table of Contents

- [Section One](#section-one)
- [Section Two](#section-two)
- [Section Three](#section-three)

## Section One

Content.

## Section Two

More content.
"""
    result = _run_check(TocCheck(), content)
    assert result.passed


def test_section_organization_valid():
    content = """# Project

## Section 1

Content.

## Section 2

Content.

## Section 3

Content.

## Section 4

Content.

## Section 5

Content.
"""
    result = _run_check(SectionOrganizationCheck(), content)
    assert result.score >= 1


def test_freshness_check():
    content = "# Project\n\nLast updated: 2026. Version 2.0.0\n\nChangelog available."
    result = _run_check(FreshnessCheck(), content)
    assert result.score >= 2


def test_formatting_check():
    content = """# Title

## Section 1

Content here.

## Section 2

- Item 1
- Item 2
- Item 3
"""
    result = _run_check(FormattingCheck(), content)
    assert result.score >= 3


def test_get_headings():
    tokens, _ = parse_markdown("# H1\n\n## H2\n\n### H3")
    headings = get_headings(tokens)
    assert len(headings) == 3
    assert headings[0] == (1, "H1", 0)
    assert headings[1] == (2, "H2", 3)
    assert headings[2] == (3, "H3", 6)


def test_count_code_blocks():
    content = "Text\n\n```python\nprint('hello')\n```\n\nMore text\n\n```bash\necho hi\n```"
    tokens, _ = parse_markdown(content)
    assert count_code_blocks(tokens) == 2
