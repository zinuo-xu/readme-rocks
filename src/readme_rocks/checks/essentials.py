"""Essential README checks: title, description, badges."""

import re

from .base import BaseCheck, CheckResult, get_headings, get_text_content, count_badges


class TitleCheck(BaseCheck):
    """Check that the README has a clear project title (H1)."""

    name = "title"
    description = "Project has a clear H1 title"
    max_points = 10

    def run(self, content, ast, md, **kwargs):
        headings = get_headings(ast)
        h1s = [(l, t) for l, t, _ in headings if l == 1]

        if not h1s:
            return CheckResult(
                name=self.name, description=self.description,
                max_points=self.max_points, score=0,
                details=["No H1 title found. Add a top-level heading with your project name."],
                passed=False,
            )

        title = h1s[0][1]
        if len(title) < 2:
            return CheckResult(
                name=self.name, description=self.description,
                max_points=self.max_points, score=3,
                details=[f"Title found but too short: '{title}'"],
                passed=False,
            )

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=10,
            details=[f"Found title: '{title}'"],
            passed=True,
        )


class DescriptionCheck(BaseCheck):
    """Check that the README has a project description."""

    name = "description"
    description = "Project description present after the title"
    max_points = 5

    def run(self, content, ast, md, **kwargs):
        headings = get_headings(ast)
        h1s = [(l, t, i) for l, t, i in headings if l == 1]

        if not h1s:
            return CheckResult(
                name=self.name, description=self.description,
                max_points=self.max_points, score=0,
                details=["No title found, cannot check description."],
                passed=False,
            )

        _, _, idx = h1s[0]
        # Look for paragraph text after the H1 heading
        for i in range(idx + 1, min(idx + 8, len(ast))):
            if ast[i].type == "inline":
                text = ast[i].content.strip()
                if text and not text.startswith("#") and len(text) > 20:
                    return CheckResult(
                        name=self.name, description=self.description,
                        max_points=self.max_points, score=5,
                        details=[f"Found description ({len(text)} chars)"],
                        passed=True,
                    )

        # Check if there's any substantial text before the next heading
        text_content = get_text_content(ast)
        first_heading_pos = text_content.find("#")
        if first_heading_pos > 0:
            desc_text = text_content[:first_heading_pos].strip()
            if len(desc_text) > 20:
                return CheckResult(
                    name=self.name, description=self.description,
                    max_points=self.max_points, score=3,
                    details=[f"Partial description found ({len(desc_text)} chars)"],
                    passed=False,
                )

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=0,
            details=["No project description found after the title."],
            passed=False,
        )


class BadgesCheck(BaseCheck):
    """Check for presence of badges (shields.io, etc.)."""

    name = "badges"
    description = "Project includes status badges"
    max_points = 10

    def run(self, content, ast, md, **kwargs):
        badge_count = count_badges(ast)

        if badge_count >= 4:
            score = 10
            details = [f"Found {badge_count} badges - excellent coverage!"]
        elif badge_count >= 2:
            score = 7
            details = [f"Found {badge_count} badges - consider adding more."]
        elif badge_count >= 1:
            score = 4
            details = [f"Found {badge_count} badge - add more for full coverage."]
        else:
            score = 0
            details = ["No badges found. Add CI status, version, and license badges."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=badge_count >= 2,
        )
