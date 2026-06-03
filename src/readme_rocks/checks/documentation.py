"""Documentation checks: API docs, examples, comprehensive docs."""

from .base import BaseCheck, CheckResult, count_code_blocks, find_section_content, get_headings


class ApiDocsCheck(BaseCheck):
    """Check that the README has API documentation."""

    name = "api_docs"
    description = "API documentation or reference provided"
    max_points = 10

    def run(self, content, ast, md, **kwargs):
        lower = content.lower()

        api_keywords = ["api", "api reference", "api documentation", "methods", "functions",
                       "parameters", "arguments", "returns", "class ", "def ", "interface",
                       "configuration", "options", "properties"]
        has_api = sum(1 for kw in api_keywords if kw in lower)

        code_blocks = count_code_blocks(ast)
        headings = get_headings(ast)
        heading_texts = [t.lower() for _, t, _ in headings]

        api_heading = any("api" in ht for ht in heading_texts) or \
                      any("reference" in ht for ht in heading_texts)

        if (has_api >= 5 or api_heading) and code_blocks >= 3:
            score = 10
            details = ["API documentation found with substantial references."]
        elif has_api >= 3 or api_heading:
            score = 7
            details = ["Some API documentation found."]
        elif has_api >= 1:
            score = 4
            details = ["Minimal API references found."]
        else:
            score = 0
            details = ["No API documentation found. Document your functions and classes."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=score >= 7,
        )


class ExamplesCheck(BaseCheck):
    """Check that the README has concrete examples."""

    name = "examples"
    description = "Code examples demonstrate usage"
    max_points = 10

    def run(self, content, ast, md, **kwargs):
        code_blocks = count_code_blocks(ast)
        lower = content.lower()

        example_keywords = ["example", "for example", "e.g.", "such as", "sample", "demo",
                           "tutorial", "walkthrough", "showcase"]
        has_example_keyword = sum(1 for kw in example_keywords if kw in lower)

        headings = get_headings(ast)
        has_example_heading = any("example" in t.lower() for _, t, _ in headings)

        score = 0
        if code_blocks >= 5:
            base = 7
        elif code_blocks >= 3:
            base = 5
        elif code_blocks >= 1:
            base = 2
        else:
            base = 0

        if has_example_heading:
            score = min(10, base + 3)
        elif has_example_keyword >= 2:
            score = min(10, base + 2)
        else:
            score = base

        if score >= 7:
            details = ["Excellent examples with code blocks."]
        elif score >= 4:
            details = ["Some examples found; consider adding more."]
        else:
            details = ["No clear examples found. Add usage examples with code blocks."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=score >= 7,
        )
