from __future__ import annotations
import argparse
import os
from pathlib import Path
from typing import List
from .analyzer import Analyzer
from .llm.explain import explain_issues
from .analyzer.reporting import AnalysisReport
from rich.console import Console
from rich.table import Table

console = Console()


def _collect_files(target: str) -> List[str]:
    p = Path(target)
    if p.is_file():
        return [str(p)]
    elif p.is_dir():
        return [str(f) for f in p.rglob("*.c") if f.is_file()]
    else:
        raise SystemExit(f"Target not found: {target}")


def _print_table(report: AnalysisReport):
    table = Table(title="KernelGuard-AI Analysis Report")
    table.add_column("File", overflow="fold")
    table.add_column("Line", justify="right")
    table.add_column("Rule", style="bold")
    table.add_column("Severity")
    table.add_column("Message", overflow="fold")
    for issue in report.issues:
        table.add_row(
            issue.file,
            str(issue.line),
            issue.rule_id,
            issue.severity,
            issue.message,
        )
    console.print(table)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="kernelguard-ai",
        description="AI-assisted static analyzer for kernel-style C code (starter kit)",
    )
    sub = parser.add_subparsers(dest="cmd", required=True)

    analyze_p = sub.add_parser("analyze", help="Analyze a file or directory of C code.")
    analyze_p.add_argument("target", help="File or directory to analyze.")
    analyze_p.add_argument("--format", choices=["table", "json"], default="table")
    analyze_p.add_argument("--llm", action="store_true", help="Use LLM to explain issues (stub)." )

    args = parser.parse_args(argv)

    if args.cmd == "analyze":
        files = _collect_files(args.target)
        analyzer = Analyzer()
        report = analyzer.analyze_files(files)
        if args.format == "table":
            _print_table(report)
        else:
            console.print_json(report.to_json())

        if args.llm and report.issues:
            explanation = explain_issues(report.issues)
            console.rule("LLM Explanation (stub)")
            console.print(explanation)


if __name__ == "__main__":
    main()
