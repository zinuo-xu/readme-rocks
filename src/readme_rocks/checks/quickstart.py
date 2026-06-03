"""Quickstart checks: installation and usage instructions."""

from .base import BaseCheck, CheckResult, count_code_blocks, find_section_content


class InstallCheck(BaseCheck):
    """Check that the README has installation instructions."""

    name = "installation"
    description = "Installation instructions provided"
    max_points = 10

    def run(self, content, ast, md, **kwargs):
        code_blocks = count_code_blocks(ast)
        lower = content.lower()

        install_keywords = ["install", "setup", "getting started", "prerequisites", "dependencies",
                           "pip install", "npm install", "cargo install", "go get", "brew install",
                           "apt-get", "yarn add", "gem install"]
        has_install_keyword = any(kw in lower for kw in install_keywords)

        if has_install_keyword and code_blocks >= 1:
            score = 10
            details = ["Installation instructions found with code examples."]
        elif has_install_keyword:
            score = 6
            details = ["Installation mentioned but missing code block examples."]
        elif code_blocks >= 2:
            score = 4
            details = ["Code blocks found but no explicit installation section."]
        else:
            score = 0
            details = ["No installation instructions found."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=score >= 6,
        )


class QuickStartCheck(BaseCheck):
    """Check that the README has quick start / usage instructions."""

    name = "quickstart"
    description = "Quick start or usage example provided"
    max_points = 10

    def run(self, content, ast, md, **kwargs):
        lower = content.lower()

        quickstart_keywords = ["quick start", "quickstart", "usage", "example", "getting started",
                               "run the following", "try it out", "basic usage", "hello world",
                               "how to use"]
        has_quickstart = any(kw in lower for kw in quickstart_keywords)

        code_blocks = count_code_blocks(ast)

        if has_quickstart and code_blocks >= 2:
            score = 10
            details = ["Quick start section found with code examples."]
        elif has_quickstart and code_blocks >= 1:
            score = 7
            details = ["Quick start found but could use more code examples."]
        elif code_blocks >= 3:
            score = 5
            details = ["Multiple code blocks found but no explicit quick start section."]
        elif code_blocks >= 1:
            score = 3
            details = ["Code block found but no quick start section."]
        else:
            score = 0
            details = ["No quick start or usage instructions found."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=score >= 7,
        )
