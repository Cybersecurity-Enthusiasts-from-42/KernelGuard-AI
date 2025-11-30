from __future__ import annotations
from typing import Iterable, List
from ..config import AnalyzerConfig, default_config
from .parser import parse_c_file, CFile
from .reporting import Issue, AnalysisReport
from ..rules import memory_safety, concurrency, style


class Analyzer:
    """Core analysis engine that ties together parsing and rule evaluation."""

    def __init__(self, config: AnalyzerConfig | None = None):
        self.config = config or default_config()

    def _load_enabled_rules(self):
        enabled_ids = {r.id for r in self.config.rules if r.enabled}
        all_rules = (
            list(memory_safety.iter_rules())
            + list(concurrency.iter_rules())
            + list(style.iter_rules())
        )
        return [r for r in all_rules if r.id in enabled_ids]

    def analyze_file(self, path: str) -> AnalysisReport:
        cfile: CFile = parse_c_file(path)
        rules = self._load_enabled_rules()
        issues: List[Issue] = []
        for rule in rules:
            issues.extend(rule.check(cfile))
        return AnalysisReport(issues=issues)

    def analyze_files(self, paths: Iterable[str]) -> AnalysisReport:
        issues: List[Issue] = []
        for p in paths:
            rep = self.analyze_file(p)
            issues.extend(rep.issues)
        return AnalysisReport(issues=issues)
