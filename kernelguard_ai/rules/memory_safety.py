from __future__ import annotations
from typing import Iterable, List
from .base import Rule
from ..analyzer.parser import CFile
from ..analyzer.reporting import Issue


class MemRuleUncheckedAlloc(Rule):
    """Detect uses of kmalloc/malloc without a NULL check.

    Extremely naive: just searches for "kmalloc(" or "malloc(" and no
    "== NULL" in the same function body.
    """

    def __init__(self):
        super().__init__(
            id="MEM001",
            name="Unchecked allocation",
            description="Potential unchecked kmalloc/malloc result.",
            severity="high",
        )

    def check(self, cfile: CFile) -> Iterable[Issue]:
        issues: List[Issue] = []
        for fn in cfile.functions:
            body_lower = fn.body.lower()
            if "kmalloc(" in body_lower or "malloc(" in body_lower:
                if "== null" not in body_lower and "!= null" not in body_lower:
                    issues.append(
                        Issue(
                            file=cfile.path,
                            line=fn.start_line,
                            rule_id=self.id,
                            severity=self.severity,
                            message="Possible unchecked heap allocation in function '%s'." % fn.name,
                            function=fn.name,
                            suggestion="Ensure the allocation result is checked against NULL before use.",
                        )
                    )
        return issues


class MemRuleUnsafeCopy(Rule):
    """Detect strcpy/strcat usage (prefer strncpy/strlcpy, etc.)."""

    def __init__(self):
        super().__init__(
            id="MEM002",
            name="Unsafe string copy",
            description="Use of strcpy/strcat which can cause buffer overflows.",
            severity="medium",
        )

    def check(self, cfile: CFile) -> Iterable[Issue]:
        issues: List[Issue] = []
        dangerous = ["strcpy(", "strcat("]
        for fn in cfile.functions:
            lower = fn.body.lower()
            if any(d in lower for d in dangerous):
                issues.append(
                    Issue(
                        file=cfile.path,
                        line=fn.start_line,
                        rule_id=self.id,
                        severity=self.severity,
                        message="Use of strcpy/strcat in function '%s'." % fn.name,
                        function=fn.name,
                        suggestion="Consider safer alternatives such as strncpy/strlcpy depending on your platform.",
                    )
                )
        return issues


def iter_rules() -> Iterable[Rule]:
    yield MemRuleUncheckedAlloc()
    yield MemRuleUnsafeCopy()
