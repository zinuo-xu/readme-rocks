"""Click-based CLI for readme-rocks with score, suggest, and generate commands."""

from __future__ import annotations

import sys
from typing import Any

import click

from . import __version__
from .generator import ReadmeTemplate, generate_template
from .reporter import format_report, print_report
from .scorer import get_default_checks, score_readme


def load_content(path: str | None) -> str:
    """Load README content from a file or stdin."""
    if path is None:
        content = sys.stdin.read()
    else:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    return content


@click.group(invoke_without_command=False)
@click.version_option(__version__, prog_name="readme-rocks")
@click.option("--color/--no-color", default=True, help="Enable or disable colored output.")
def main(color: bool) -> None:
    """readme-rocks: Analyze, score, and generate stellar GitHub READMEs."""


@main.command()
@click.argument("path", type=click.Path(exists=True, dir_okay=False), required=False)
@click.option("--verbose", "-v", is_flag=True, help="Show detailed breakdown for each check.")
@click.option("--json", "json_output", is_flag=True, help="Output results as JSON.")
def score(path: str | None, verbose: bool, json_output: bool) -> None:
    """Score a README file against quality checks.

    PATH is the path to the README file. Reads from stdin if not provided.
    """
    content = load_content(path)

    check_results = score_readme(content)

    if json_output:
        import json

        output = {
            "score": check_results.total_score,
            "max_score": check_results.max_score,
            "letter_grade": check_results.letter_grade,
            "checks": [
                {
                    "name": r.name,
                    "score": r.score,
                    "max_points": r.max_points,
                    "passed": r.passed,
                    "details": r.details,
                }
                for r in check_results.results
            ],
        }
        click.echo(json.dumps(output, indent=2))
    else:
        print_report(check_results, verbose=verbose)


@main.command()
@click.argument("path", type=click.Path(exists=True, dir_okay=False), required=False)
def suggest(path: str | None) -> None:
    """Analyze a README and suggest improvements.

    PATH is the path to the README file. Reads from stdin if not provided.
    """
    content = load_content(path)
    report = score_readme(content)

    click.echo()
    click.echo(click.style(" README Improvement Suggestions ", bold=True, fg="yellow", bg="blue"))
    click.echo()

    if report.total_score >= 90:
        click.echo(click.style(" Great README! Here are some polish suggestions:", bold=True, fg="green"))
    else:
        click.echo(click.style(" Areas for improvement:", bold=True, fg="yellow"))

    click.echo()

    for result in report.results:
        if not result.passed:
            click.echo(click.style(f" [{result.name}] ({result.score}/{result.max_points})", bold=True))
            for detail in result.details:
                click.echo(f"   {detail}")
            click.echo()

    if all(r.passed for r in report.results):
        click.echo(click.style(" All checks pass! Your README looks great. ", bold=True, fg="green"))
        click.echo()


@main.command()
@click.option("--name", prompt="Project name", help="Name of the project.")
@click.option("--description", prompt="Project description", default="", help="Short project description.")
@click.option("--owner", prompt="GitHub owner/org", default="username", help="GitHub owner or organization.")
@click.option("--repo", prompt="Repository name", default="project", help="GitHub repository name.")
@click.option("--no-badges", is_flag=True, help="Skip badges section.")
@click.option("--no-toc", is_flag=True, help="Skip table of contents.")
@click.option("--no-install", is_flag=True, help="Skip installation section.")
@click.option("--output", "-o", type=click.Path(dir_okay=False), help="Output file path.")
@click.option("--no-usage", is_flag=True, help="Skip usage section.")
def generate(name: str, description: str, owner: str, repo: str,
             no_badges: bool, no_toc: bool, no_install: bool,
             no_usage: bool, output: str | None) -> None:
    """Generate a high-quality README template."""
    tmpl = ReadmeTemplate(
        project_name=name,
        description=description,
        include_badges=not no_badges,
        include_toc=not no_toc,
        include_installation=not no_install,
        include_usage=not no_usage,
        include_contributing=True,
        include_license=True,
    )

    result = generate_template(tmpl, owner=owner, repo=repo)

    if output:
        with open(output, "w", encoding="utf-8") as f:
            f.write(result)
        click.echo(click.style(f" README generated at {output} ", bold=True, fg="white", bg="green"))
    else:
        click.echo(result)
