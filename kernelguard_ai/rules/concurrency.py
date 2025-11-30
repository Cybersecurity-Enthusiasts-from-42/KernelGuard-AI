from __future__ import annotations
from typing import Iterable, List
from .base import Rule
from ..analyzer.parser import CFile
from ..analyzer.reporting import Issue


class ConcRuleMissingLock(Rule):
    """Naive heuristic for missing lock around critical section.

    Looks for functions that call spin_lock() or mutex_lock() but never call
    the corresponding unlock in the same body.
    """

    def __init__(self):
        super().__init__(
            id="CONC001",
            name="Potential missing unlock",
            description="spin_lock/mutex_lock without unlock in same function.",
            severity="high",
        )

    def check(self, cfile: CFile) -> Iterable[Issue]:
        issues: List[Issue] = []
        for fn in cfile.functions:
            body = fn.body
            has_lock = ("spin_lock(" in body) or ("mutex_lock(" in body)
            has_unlock = ("spin_unlock(" in body) or ("mutex_unlock(" in body)
            if has_lock and not has_unlock:
                issues.append(
                    Issue(
                        file=cfile.path,
                        line=fn.start_line,
                        rule_id=self.id,
                        severity=self.severity,
                        message="Lock acquired but not obviously released in function '%s'." % fn.name,
                        function=fn.name,
                        suggestion="Verify that all code paths release the lock with spin_unlock/mutex_unlock.",
                    )
                )
        return issues


def iter_rules() -> Iterable[Rule]:
    yield ConcRuleMissingLock()
