"""Structure checks: table of contents and section organization."""

from .base import BaseCheck, CheckResult, find_toc, get_headings


class TocCheck(BaseCheck):
    """Check that the README has a table of contents."""

    name = "toc"
    description = "Table of Contents present"
    max_points = 3

    def run(self, content, ast, md, **kwargs):
        has_toc = find_toc(ast)

        if has_toc:
            return CheckResult(
                name=self.name, description=self.description,
                max_points=self.max_points, score=3,
                details=["Table of Contents found."],
                passed=True,
            )

        headings = get_headings(ast)
        if len(headings) >= 4:
            return CheckResult(
                name=self.name, description=self.description,
                max_points=self.max_points, score=0,
                details=["Multiple sections but no Table of Contents. Consider adding one for navigation."],
                passed=False,
            )

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=0,
            details=["No Table of Contents found."],
            passed=False,
        )


class SectionOrganizationCheck(BaseCheck):
    """Check that sections are well-organized."""

    name = "section_organization"
    description = "Sections are well-organized"
    max_points = 2

    def run(self, content, ast, md, **kwargs):
        headings = get_headings(ast)

        if not headings:
            return CheckResult(
                name=self.name, description=self.description,
                max_points=self.max_points, score=0,
                details=["No sections found in the README."],
                passed=False,
            )

        h1_count = sum(1 for l, _, _ in headings if l == 1)
        h2_count = sum(1 for l, _, _ in headings if l == 2)
        total = len(headings)

        if total >= 5 and h1_count <= 2 and h2_count >= 3:
            score = 2
            details = [f"Well-organized with {total} sections."]
        elif total >= 3:
            score = 1
            details = [f"Has {total} sections; consider adding more structure."]
        else:
            score = 0
            details = [f"Only {total} sections found. Add more structure to your README."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=score >= 1,
        )
