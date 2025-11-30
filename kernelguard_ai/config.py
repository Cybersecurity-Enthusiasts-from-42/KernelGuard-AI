"""Configuration helpers for KernelGuard-AI.

In a real project this might load YAML/JSON configs,
rule enable/disable flags, severity levels, etc.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import List


@dataclass
class RuleConfig:
    id: str
    enabled: bool = True
    severity: str = "medium"  # low, medium, high


@dataclass
class AnalyzerConfig:
    rules: List[RuleConfig]


def default_config() -> AnalyzerConfig:
    """Return a default configuration with core rule sets enabled."""
    return AnalyzerConfig(
        rules=[
            RuleConfig(id="MEM001"),
            RuleConfig(id="MEM002"),
            RuleConfig(id="CONC001"),
            RuleConfig(id="STYLE001"),
        ]
    )
