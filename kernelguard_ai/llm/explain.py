from __future__ import annotations
from typing import Iterable
from ..analyzer.reporting import Issue


def explain_issues(issues: Iterable[Issue]) -> str:
    """Stub for LLM-enhanced explanations.

    In a real implementation this function would:
    - Serialize the issues into a prompt.
    - Call your chosen LLM API (OpenAI, local, etc.).
    - Return a nicely formatted explanation and remediation plan.

    For now, we just return a placeholder string.
    """
    count = len(list(issues))
    return f"[LLM placeholder] Would generate a detailed explanation for {count} issues here."
