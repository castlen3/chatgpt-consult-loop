#!/usr/bin/env python3
"""
chatgpt-consult-loop — Template Processor & Log Manager

Usage:
  from consult_loop import fill_template, save_round

  prompt = fill_template("plan_review", **{"原始任務描述": "...", ...})
  path = save_round("plan_review", prompt, chatgpt_answer)
"""

from datetime import datetime
from pathlib import Path
import re
from typing import List

SKILL_DIR = Path(__file__).parent.parent
TEMPLATE_DIR = SKILL_DIR / "templates"
LOG_DIR = SKILL_DIR / "logs"
LOG_DIR.mkdir(exist_ok=True)

_PLACEHOLDER_RE = re.compile(r"{{\s*([^{}]+?)\s*}}")


def load_template(name: str) -> str:
    """Load a template file by name, without the .md suffix."""
    path = TEMPLATE_DIR / f"{name}.md"
    if not path.exists():
        raise FileNotFoundError(f"Template not found: {path}")
    return path.read_text(encoding="utf-8")


def find_placeholders(content: str) -> List[str]:
    """Return sorted unique {{placeholder}} names still present in content."""
    return sorted(set(placeholder.strip() for placeholder in _PLACEHOLDER_RE.findall(content)))


def fill_template(name: str, strict: bool = False, **kwargs) -> str:
    """
    Load a template and replace {{欄位}} placeholders.

    Args:
        name: Template filename without .md, for example "plan_review".
        strict: If True, raise ValueError when placeholders remain unfilled.
        **kwargs: Placeholder names and replacement values.

    Returns:
        Filled template content.
    """
    content = load_template(name)
    for key, value in kwargs.items():
        content = content.replace("{{" + key + "}}", str(value))

    if strict:
        missing = find_placeholders(content)
        if missing:
            raise ValueError(
                "Unfilled template placeholders: " + ", ".join(missing)
            )

    return content


def get_next_log_number() -> int:
    """Return the next sequential log number."""
    existing = list(LOG_DIR.glob("*.md"))
    if not existing:
        return 1
    numbers = []
    for f in existing:
        try:
            numbers.append(int(f.stem.split("_")[0]))
        except (ValueError, IndexError):
            pass
    return max(numbers, default=0) + 1


def save_round(round_type: str, prompt: str, answer: str,
               worker_judgment: str = "") -> Path:
    """
    Save one consultation round to logs/.

    Args:
        round_type: bootstrap / plan_review / stuck / completion_review.
        prompt: Full prompt sent to ChatGPT.
        answer: ChatGPT response.
        worker_judgment: Optional worker adoption / rejection judgment.

    Returns:
        Path to the saved markdown log.
    """
    num = get_next_log_number()
    filename = f"{num:03d}_{round_type}.md"
    output_path = LOG_DIR / filename
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    md = f"# Consult Loop — {round_type.replace('_', ' ').title()}\n\n"
    md += f"- **Time**: {timestamp}\n- **Round**: {round_type}\n- **Number**: {num:03d}\n\n"
    md += f"## Prompt\n\n{prompt}\n\n## ChatGPT Response\n\n{answer}\n"
    if worker_judgment:
        md += f"\n## Worker Judgment\n\n{worker_judgment}\n"

    output_path.write_text(md, encoding="utf-8")
    return output_path
