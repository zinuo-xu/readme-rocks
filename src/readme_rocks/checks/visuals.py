"""Visual and structural checks: screenshots, logos, formatting."""

from .base import BaseCheck, CheckResult, count_images, find_section_content, get_headings, get_text_content


class ScreenshotsCheck(BaseCheck):
    """Check for screenshots, demos, or visual aids."""

    name = "screenshots"
    description = "Screenshots or visual aids included"
    max_points = 5

    def run(self, content, ast, md, **kwargs):
        image_urls = count_images(ast)
        lower = content.lower()

        visual_keywords = ["screenshot", "demo", "preview", "example output",
                          "showcase", "screencast", "gif", "video", "animation"]
        has_visual_keyword = any(kw in lower for kw in visual_keywords)

        image_count = len(image_urls)

        if image_count >= 3:
            score = 5
            details = [f"Found {image_count} images - great visual documentation."]
        elif image_count >= 1:
            score = 3
            details = [f"Found {image_count} image. Consider adding more screenshots."]
        elif has_visual_keyword:
            score = 2
            details = ["Visuals mentioned but no actual images found."]
        else:
            score = 0
            details = ["No screenshots or images found. Add visual aids to showcase your project."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=image_count >= 1,
        )


class LogoCheck(BaseCheck):
    """Check for a project logo or banner."""

    name = "logo"
    description = "Project logo or banner present"
    max_points = 5

    def run(self, content, ast, md, **kwargs):
        image_urls = count_images(ast)
        headings = get_headings(ast)

        # Check if there's an image near the top (before the first heading or within first few tokens)
        logo_candidates = []
        for i, token in enumerate(ast[:20]):  # Check first 20 tokens
            if token.type == "inline":
                for child in token.children or []:
                    if child.type == "image":
                        logo_candidates.append(child.attrs.get("src", ""))

        if logo_candidates:
            score = 5
            details = ["Logo or banner image found near the top."]
        elif image_urls:
            score = 3
            details = ["Images found but none positioned as a logo near the top."]
        else:
            score = 0
            details = ["No logo found. Add a project logo to make your README stand out."]

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=len(logo_candidates) >= 1,
        )


class FormattingCheck(BaseCheck):
    """Check for proper markdown formatting and structure."""

    name = "formatting"
    description = "Well-formatted with proper structure"
    max_points = 5

    def run(self, content, ast, md, **kwargs):
        headings = get_headings(ast)
        text_content = get_text_content(ast)
        issues: list[str] = []

        # Check heading hierarchy (no skipping levels)
        h_levels = [lvl for lvl, _, _ in headings]
        for i in range(1, len(h_levels)):
            if h_levels[i] > h_levels[i - 1] + 1:
                issues.append(f"Heading level skipped: h{h_levels[i-1]} -> h{h_levels[i]}")

        # Check for very long paragraphs (hard to read)
        for token in ast:
            if token.type == "inline":
                content_len = len(token.content)
                if content_len > 500:
                    issues.append(f"Very long paragraph ({content_len} chars) - consider splitting.")
                    break

        # Check for proper list formatting
        list_items = sum(1 for t in ast if t.type == "list_item_open")
        has_lists = list_items > 0

        score = self.max_points
        deductions = len(issues) * 2
        score = max(0, score - deductions)

        if score == self.max_points and has_lists:
            details = ["Well-formatted with good structure, lists, and proper heading hierarchy."]
        elif score >= 3:
            details = ["Generally well-formatted."]
            details.extend(issues)
        else:
            details = ["Some formatting issues found."]
            details.extend(issues) if issues else details.append("Consider using lists and proper heading hierarchy.")

        return CheckResult(
            name=self.name, description=self.description,
            max_points=self.max_points, score=score,
            details=details,
            passed=score >= 3,
        )
