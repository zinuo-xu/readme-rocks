"""Freshness checks: recent activity and update indicators."""

import re
from datetime import datetime, timezone

from .base import BaseCheck, CheckResult


class FreshnessCheck(BaseCheck):
    """Check that the README shows signs of recent activity."""

    name = "freshness"
    description = "README shows recent activity or maintenance"
    max_points = 5

    def run(self, content, ast, md, **kwargs):
        lower = content.lower()
        details: list[str] = []
        score = 0

        # Check for date mentions (e.g., "2025", "2026", "January 2026")
        current_year = datetime.now(timezone.utc).year
        year_pattern = re.compile(r"\b(20\d{2})\b")
        years_found = year_pattern.findall(content)
        recent_years = [y for y in years_found if int(y) >= current_year - 2]

        if recent_years:
            score += 2
            details.append(f"Recent year(s) found: {', '.join(sorted(set(recent_years)))}")

        # Check for "last updated" or "last modified"
        if "last updated" in lower or "last modified" in lower or "updated:" in lower:
            score += 1
            details.append("Last updated date mentioned.")

        # Check for recent changelog reference
        if "changelog" in lower or "release notes" in lower:
            score += 1
            details.append("Changelog or release notes referenced.")

        # Check for version number
        version_pattern = re.compile(r"\b\d+\.\d+\.\d+\b")
        versions = version_pattern.findall(content)
        if versions:
            score += 1
            details.append(f"Version number(s) found: {', '.join(versions[:3])}")

        if score == 0:
            details = ["No freshness indicators found. Add recent dates or version info."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=score >= 2,
        )
