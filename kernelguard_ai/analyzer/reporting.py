from __future__ import annotations
from dataclasses import dataclass, asdict
from typing import List, Dict, Any
import json


@dataclass
class Issue:
    file: str
    line: int
    rule_id: str
    severity: str
    message: str
    function: str | None = None
    suggestion: str | None = None


@dataclass
class AnalysisReport:
    issues: List[Issue]

    def to_dict(self) -> Dict[str, Any]:
        return {"issues": [asdict(i) for i in self.issues]}

    def to_json(self, indent: int = 2) -> str:
        return json.dumps(self.to_dict(), indent=indent)
