"""Weighted scoring engine that aggregates all checks into a 100-point score."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from markdown_it.token import Token
from markdown_it import MarkdownIt

from .checks.base import BaseCheck, CheckResult
from .checks.essentials import TitleCheck, DescriptionCheck, BadgesCheck
from .checks.quickstart import InstallCheck, QuickStartCheck
from .checks.documentation import ApiDocsCheck, ExamplesCheck
from .checks.community import ContributingCheck, LicenseCheck, CodeOfConductCheck
from .checks.visuals import ScreenshotsCheck, LogoCheck, FormattingCheck
from .checks.structure import TocCheck, SectionOrganizationCheck
from .checks.freshness import FreshnessCheck
from .parser import parse_markdown


@dataclass
class ScoreReport:
    """Full scoring report for a README."""

    total_score: int
    max_score: int = 100
    results: list[CheckResult] = field(default_factory=list)
    letter_grade: str = "F"
    breakdown_by_category: dict[str, dict[str, Any]] = field(default_factory=dict)


def get_default_checks() -> list[BaseCheck]:
    """Return the default set of all checks."""
    return [
        # Essentials (25 pts)
        TitleCheck(),
        DescriptionCheck(),
        BadgesCheck(),
        # Quickstart (20 pts)
        InstallCheck(),
        QuickStartCheck(),
        # Documentation (20 pts)
        ApiDocsCheck(),
        ExamplesCheck(),
        # Community (15 pts)
        ContributingCheck(),
        LicenseCheck(),
        CodeOfConductCheck(),
        # Visuals (10 pts)
        ScreenshotsCheck(),
        LogoCheck(),
        FormattingCheck(),
        # Structure (5 pts)
        TocCheck(),
        SectionOrganizationCheck(),
        # Freshness (5 pts)
        FreshnessCheck(),
    ]


def letter_grade(score: int, max_score: int = 100) -> str:
    """Convert a numerical score to a letter grade."""
    percentage = (score / max_score) * 100
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 65:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"


def score_readme(content: str, checks: list[BaseCheck] | None = None, **kwargs: Any) -> ScoreReport:
    """Run all checks against README content and produce a ScoreReport.

    Args:
        content: Raw markdown content of the README.
        checks: Optional list of checks to run. Defaults to all checks.
        **kwargs: Additional keyword arguments passed to each check.

    Returns:
        A ScoreReport with total score, individual results, and letter grade.
    """
    tokens, md = parse_markdown(content)

    if checks is None:
        checks = get_default_checks()

    results: list[CheckResult] = []
    total_score = 0
    total_max = 0

    for check in checks:
        result = check.run(content, tokens, md, **kwargs)
        results.append(result)
        total_score += result.score
        total_max += result.max_points

    # Normalize to 100-point scale
    if total_max > 0:
        total_score = int((total_score / total_max) * 100)
    else:
        total_score = 0

    grade = letter_grade(total_score)

    # Build category breakdown
    categories = {
        "Essentials": [r for r in results if r.name in ("title", "description", "badges")],
        "Quickstart": [r for r in results if r.name in ("installation", "quickstart")],
        "Documentation": [r for r in results if r.name in ("api_docs", "examples")],
        "Community": [r for r in results if r.name in ("contributing", "license", "code_of_conduct")],
        "Visuals": [r for r in results if r.name in ("screenshots", "logo", "formatting")],
        "Structure": [r for r in results if r.name in ("toc", "section_organization")],
        "Freshness": [r for r in results if r.name in ("freshness")],
    }

    breakdown: dict[str, dict[str, Any]] = {}
    for cat_name, cat_results in categories.items():
        if cat_results:
            cat_score = sum(r.score for r in cat_results)
            cat_max = sum(r.max_points for r in cat_results)
            breakdown[cat_name] = {
                "score": cat_score,
                "max": cat_max,
                "percentage": round((cat_score / cat_max) * 100, 1) if cat_max > 0 else 0,
                "checks": cat_results,
            }

    return ScoreReport(
        total_score=total_score,
        max_score=100,
        results=results,
        letter_grade=grade,
        breakdown_by_category=breakdown,
    )
