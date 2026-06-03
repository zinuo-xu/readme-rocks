"""Community checks: contributing guide, license, code of conduct."""

from .base import BaseCheck, CheckResult, find_section_content, get_headings


class ContributingCheck(BaseCheck):
    """Check that the README has contributing guidelines."""

    name = "contributing"
    description = "Contributing guidelines provided"
    max_points = 5

    def run(self, content, ast, md, **kwargs):
        lower = content.lower()
        headings = get_headings(ast)
        heading_texts = [t.lower() for _, t, _ in headings]

        has_section = any("contributing" in ht for ht in heading_texts)
        has_keywords = "contributing" in lower or "how to contribute" in lower or \
                       "contribute" in lower

        if has_section:
            score = 5
            details = ["Contributing section found."]
        elif has_keywords:
            score = 3
            details = ["Contributing mentioned but no dedicated section."]
        else:
            score = 0
            details = ["No contributing guidelines found. Consider adding a Contributing section."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=score >= 3,
        )


class LicenseCheck(BaseCheck):
    """Check that the README mentions a license."""

    name = "license"
    description = "License information included"
    max_points = 5

    def run(self, content, ast, md, **kwargs):
        lower = content.lower()

        license_indicators = ["license", "licence", "mit", "apache 2.0", "gpl", "bsd",
                             "lgpl", "mpl", "unlicense", "isc"]
        has_license = any(ind in lower for ind in license_indicators)
        has_license_section = any("license" in t.lower() for _, t, _ in get_headings(ast))

        if has_license_section:
            score = 5
            details = ["License section found."]
        elif has_license:
            score = 3
            details = ["License mentioned but no dedicated section."]
        else:
            score = 0
            details = ["No license information found. Add a license to your project."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=score >= 3,
        )


class CodeOfConductCheck(BaseCheck):
    """Check that the README references a Code of Conduct."""

    name = "code_of_conduct"
    description = "Code of Conduct referenced"
    max_points = 5

    def run(self, content, ast, md, **kwargs):
        lower = content.lower()

        coc_indicators = ["code of conduct", "codeofconduct", "coc", "code-of-conduct",
                         "contributor covenant", "contributor-covenant",
                         "conduct", "inclusion"]
        has_coc = any(ind in lower for ind in coc_indicators)
        has_coc_section = any("conduct" in t.lower() for _, t, _ in get_headings(ast))

        if has_coc_section:
            score = 5
            details = ["Code of Conduct section found."]
        elif has_coc:
            score = 3
            details = ["Code of Conduct referenced but no dedicated section."]
        else:
            score = 0
            details = ["No Code of Conduct found. Consider adding one for community health."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=score >= 3,
        )
