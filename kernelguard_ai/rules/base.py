from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol, Iterable
from ..analyzer.parser import CFile
from ..analyzer.reporting import Issue


@dataclass
class Rule:
    id: str
    name: str
    description: str
    severity: str

    def check(self, cfile: CFile) -> Iterable[Issue]:
        raise NotImplementedError


class RuleFactory(Protocol):
    def __call__(self) -> Rule: ...
