from __future__ import annotations
from typing import Iterable, List
from .base import Rule
from ..analyzer.parser import CFile
from ..analyzer.reporting import Issue


class StyleRuleLongFunction(Rule):
    """Warn on very long functions (over N lines)."""

    MAX_LINES = 80

    def __init__(self):
        super().__init__(
            id="STYLE001",
            name="Long function body",
            description="Function longer than %d lines." % self.MAX_LINES,
            severity="low",
        )

    def check(self, cfile: CFile) -> Iterable[Issue]:
        issues: List[Issue] = []
        for fn in cfile.functions:
            length = fn.end_line - fn.start_line + 1
            if length > self.MAX_LINES:
                issues.append(
                    Issue(
                        file=cfile.path,
                        line=fn.start_line,
                        rule_id=self.id,
                        severity=self.severity,
                        message=(
                            "Function '%s' is %d lines long (threshold %d)."
                            % (fn.name, length, self.MAX_LINES)
                        ),
                        function=fn.name,
                        suggestion="Consider splitting this function into smaller logical units.",
                    )
                )
        return issues


def iter_rules() -> Iterable[Rule]:
    yield StyleRuleLongFunction()
