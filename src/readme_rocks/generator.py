"""README template generator for creating high-quality README files."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ReadmeTemplate:
    """A README template with configurable sections."""

    project_name: str
    description: str = ""
    include_badges: bool = True
    include_toc: bool = True
    include_installation: bool = True
    include_usage: bool = True
    include_api: bool = False
    include_contributing: bool = True
    include_license: bool = True
    include_coc: bool = False
    sections: list[dict[str, str]] = field(default_factory=list)
    extra_badges: list[str] = field(default_factory=list)


DEFAULT_BADGES = """
<p align="center">
  <img src="https://img.shields.io/badge/python-3.11%2B-blue" alt="Python Version">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/github/actions/workflow/status/{owner}/{repo}/ci.yml" alt="CI Status">
  <img src="https://img.shields.io/github/issues/{owner}/{repo}" alt="Issues">
</p>
"""


def generate_template(template: ReadmeTemplate, **kwargs: Any) -> str:
    """Generate a README template based on the specified configuration.

    Args:
        template: Template configuration.
        **kwargs: Additional variables for substitution (e.g., owner, repo).

    Returns:
        Generated README markdown content.
    """
    lines: list[str] = []
    owner = kwargs.get("owner", "username")
    repo = kwargs.get("repo", "project")

    # Title
    lines.append(f"# {template.project_name}")
    lines.append("")

    # Badges
    if template.include_badges:
        badge_block = DEFAULT_BADGES.format(owner=owner, repo=repo)
        lines.append(badge_block.strip())
        lines.append("")

    # Description
    if template.description:
        lines.append(template.description)
        lines.append("")

    # Table of Contents
    if template.include_toc:
        lines.append("## Table of Contents")
        lines.append("")
        toc_items = []
        if template.include_installation:
            toc_items.append("- [Installation](#installation)")
        if template.include_usage:
            toc_items.append("- [Usage](#usage)")
        if template.include_api:
            toc_items.append("- [API Reference](#api-reference)")
        if template.include_contributing:
            toc_items.append("- [Contributing](#contributing)")
        if template.include_license:
            toc_items.append("- [License](#license)")
        if template.include_coc:
            toc_items.append("- [Code of Conduct](#code-of-conduct)")
        lines.extend(toc_items)
        lines.append("")

    # Custom sections
    for section in template.sections:
        section_title = section.get("title", "Section")
        section_content = section.get("content", "")
        lines.append(f"## {section_title}")
        lines.append("")
        if section_content:
            lines.append(section_content)
            lines.append("")

    # Installation
    if template.include_installation:
        lines.append("## Installation")
        lines.append("")
        lines.append("```bash")
        lines.append(f"pip install {template.project_name.lower().replace(' ', '-')}")
        lines.append("```")
        lines.append("")
        lines.append("Or install from source:")
        lines.append("")
        lines.append("```bash")
        lines.append(f"git clone https://github.com/{owner}/{repo}.git")
        lines.append(f"cd {repo}")
        lines.append("pip install -e .")
        lines.append("```")
        lines.append("")

    # Usage
    if template.include_usage:
        lines.append("## Usage")
        lines.append("")
        lines.append("```python")
        lines.append(f"import {template.project_name.lower().replace(' ', '_')}")
        lines.append("")
        lines.append("# Example usage")
        lines.append(f"result = {template.project_name.lower().replace(' ', '_')}.hello()")
        lines.append("print(result)")
        lines.append("```")
        lines.append("")
        lines.append("More examples can be found in the [examples](./examples) directory.")
        lines.append("")

    # API Reference
    if template.include_api:
        lines.append("## API Reference")
        lines.append("")
        lines.append("### `main()`")
        lines.append("")
        lines.append("Entry point for the application. Initializes and runs the main logic.")
        lines.append("")
        lines.append("**Parameters:**")
        lines.append("")
        lines.append("| Parameter | Type | Description |")
        lines.append("|-----------|------|-------------|")
        lines.append("| `config` | `dict` | Optional configuration dictionary |")
        lines.append("| `verbose` | `bool` | Enable verbose output |")
        lines.append("")
        lines.append("**Returns:**")
        lines.append("")
        lines.append("`int` — Exit code (0 for success).")
        lines.append("")

    # Contributing
    if template.include_contributing:
        lines.append("## Contributing")
        lines.append("")
        lines.append("Contributions are welcome! Please read our [contributing guidelines](CONTRIBUTING.md) first.")
        lines.append("")
        lines.append("1. Fork the repository")
        lines.append("2. Create your feature branch (`git checkout -b feature/amazing-feature`)")
        lines.append("3. Commit your changes (`git commit -m 'Add amazing feature'`)")
        lines.append("4. Push to the branch (`git push origin feature/amazing-feature`)")
        lines.append("5. Open a Pull Request")
        lines.append("")

    # Code of Conduct
    if template.include_coc:
        lines.append("## Code of Conduct")
        lines.append("")
        lines.append("This project adheres to the [Contributor Covenant](CODE_OF_CONDUCT.md) code of conduct.")
        lines.append("By participating, you are expected to uphold this code.")
        lines.append("")

    # License
    if template.include_license:
        lines.append("## License")
        lines.append("")
        lines.append(f"This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.")
        lines.append("")

    return "\n".join(lines)
