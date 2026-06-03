"""Rich-formatted report output with letter grades and visual breakdown."""

from typing import Any

from rich.columns import Columns
from rich.console import Console
from rich.panel import Panel
from rich.progress_bar import ProgressBar
from rich.table import Table
from rich.text import Text
from rich.tree import Tree

from .scorer import ScoreReport, letter_grade


def color_from_score(score: int, max_score: int) -> str:
    """Return a Rich color string based on percentage."""
    pct = (score / max_score) * 100 if max_score > 0 else 0
    if pct >= 90:
        return "green"
    elif pct >= 80:
        return "cyan"
    elif pct >= 65:
        return "yellow"
    elif pct >= 50:
        return "orange3"
    else:
        return "red"


def grade_color(grade: str) -> str:
    """Return color for a letter grade."""
    return {
        "A": "green",
        "B": "cyan",
        "C": "yellow",
        "D": "orange3",
        "F": "red",
    }.get(grade, "white")


def format_report(report: ScoreReport, verbose: bool = False) -> str:
    """Format a ScoreReport as a Rich-renderable string.

    Args:
        report: The score report to format.
        verbose: If True, include detailed breakdown for each check.

    Returns:
        A string with the formatted report (Rich markup).
    """
    console = Console(width=80, force_terminal=True, color_system="truecolor")
    output_parts: list[str] = []

    # Capture output
    import io
    buf = io.StringIO()
    render_console = Console(file=buf, width=80, force_terminal=True, color_system="truecolor")

    # Title
    title = Text()
    title.append(" README Rocks! ", style="bold white on blue")
    title.append(f"  Score: {report.total_score}/{report.max_score}  ")
    render_console.print()
    render_console.print(title)
    render_console.print()

    # Grade banner
    grade = report.letter_grade
    grade_color_val = grade_color(grade)
    grade_text = Text()
    grade_text.append(f"  Letter Grade: {grade}  ", style=f"bold white on {grade_color_val}")
    render_console.print(Panel(grade_text, expand=False))

    # Progress bar
    pct = report.total_score
    bar = ProgressBar(pct, width=50)
    render_console.print()
    render_console.print(Text("  Overall Score", style="bold"))
    render_console.print(bar)
    render_console.print()

    # Category breakdown tree
    tree = Tree(Text("Category Breakdown", style="bold underline"))
    for cat_name, cat_data in report.breakdown_by_category.items():
        cat_pct = cat_data["percentage"]
        color = color_from_score(cat_data["score"], cat_data["max"])
        node_label = Text(f"{cat_name}: ", style="bold")
        node_label.append(f"{cat_data['score']}/{cat_data['max']} ({cat_pct}%)", style=color)
        cat_node = tree.add(node_label)

        if verbose:
            for check_result in cat_data["checks"]:
                check_color = "green" if check_result.passed else "red"
                check_text = Text(f"  {check_result.name}: {check_result.score}/{check_result.max_points}")
                check_text.stylize(check_color)
                cat_node.add(check_text)
                for detail in check_result.details:
                    cat_node.add(Text(f"    - {detail}", style="dim"))

    render_console.print(tree)
    render_console.print()

    # Summary table of all checks
    if verbose:
        table = Table(title="All Checks Detail", box=None)
        table.add_column("Check", style="bold")
        table.add_column("Score", justify="center")
        table.add_column("Max", justify="center")
        table.add_column("Status")
        table.add_column("Details")

        for result in report.results:
            status = "[green]PASS[/]" if result.passed else "[red]FAIL[/]"
            detail_first = result.details[0] if result.details else ""
            table.add_row(
                result.name,
                str(result.score),
                str(result.max_points),
                status,
                detail_first,
            )
        render_console.print(table)
        render_console.print()

    # Recommendation
    if report.total_score < 90:
        render_console.print(Text(" Recommendations:", style="bold yellow"))
        for result in report.results:
            if not result.passed:
                for detail in result.details:
                    render_console.print(f"  - {detail}")
        render_console.print()

    return buf.getvalue()


def print_report(report: ScoreReport, verbose: bool = False) -> None:
    """Print a formatted report to the console."""
    console = Console(color_system="truecolor")
    title = Text()
    title.append(" README Rocks! ", style="bold white on blue")
    title.append(f"  Score: {report.total_score}/{report.max_score}  ")
    console.print()
    console.print(title)
    console.print()

    grade = report.letter_grade
    gc = grade_color(grade)
    grade_text = Text()
    grade_text.append(f"  Letter Grade: {grade}  ", style=f"bold white on {gc}")
    console.print(Panel(grade_text, expand=False))

    pct = report.total_score
    bar = ProgressBar(pct, width=50)
    console.print()
    console.print(Text("  Overall Score", style="bold"))
    console.print(bar)
    console.print()

    # Category breakdown
    tree = Tree(Text("Category Breakdown", style="bold underline"))
    for cat_name, cat_data in report.breakdown_by_category.items():
        cat_pct = cat_data["percentage"]
        color = color_from_score(cat_data["score"], cat_data["max"])
        node_label = Text(f"{cat_name}: ", style="bold")
        node_label.append(f"{cat_data['score']}/{cat_data['max']} ({cat_pct}%)", style=color)
        cat_node = tree.add(node_label)

        if verbose:
            for check_result in cat_data["checks"]:
                check_color = "green" if check_result.passed else "red"
                check_text = Text(f"  {check_result.name}: {check_result.score}/{check_result.max_points}")
                check_text.stylize(check_color)
                cat_node.add(check_text)
                for detail in check_result.details:
                    cat_node.add(Text(f"    - {detail}", style="dim"))

    console.print(tree)
    console.print()

    if verbose:
        table = Table(title="All Checks Detail", box=None)
        table.add_column("Check", style="bold")
        table.add_column("Score", justify="center")
        table.add_column("Max", justify="center")
        table.add_column("Status")
        table.add_column("Details")

        for result in report.results:
            status = "[green]PASS[/]" if result.passed else "[red]FAIL[/]"
            detail_first = result.details[0] if result.details else ""
            table.add_row(
                result.name,
                str(result.score),
                str(result.max_points),
                status,
                detail_first,
            )
        console.print(table)
        console.print()

    if report.total_score < 90:
        console.print(Text(" Recommendations:", style="bold yellow"))
        for result in report.results:
            if not result.passed:
                for detail in result.details:
                    console.print(f"  - {detail}")
        console.print()
