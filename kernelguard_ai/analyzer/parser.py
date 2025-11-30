"""Very simplified C parser placeholder.

This is **not** a real C parser. It only tokenizes the file and detects
a few crude patterns so that the rest of the framework is testable.

Replace this with a real C parser (e.g., Clang, pycparser, tree-sitter)
once you're ready.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import List


@dataclass
class CFunction:
    name: str
    body: str
    start_line: int
    end_line: int


@dataclass
class CFile:
    path: str
    functions: List[CFunction]
    raw_source: str


def parse_c_file(path: str) -> CFile:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        src = f.read()

    # Extremely naive function splitter: split on "{" and "}" and look for
    # lines with "(" and ")" as a crude function signature.
    lines = src.splitlines()
    functions: List[CFunction] = []

    brace_stack = []
    current_fn_name = None
    current_start = None

    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if "(" in stripped and ")" in stripped and "{" in stripped and current_fn_name is None:
            # treat as a function header
            header = stripped.split("(")[0].split()  # type + name
            if header:
                current_fn_name = header[-1]
                current_start = idx
                brace_stack.append("{")
        elif "{" in stripped:
            brace_stack.append("{")
        if "}" in stripped and brace_stack:
            brace_stack.pop()
            if current_fn_name is not None and not brace_stack:
                end_line = idx
                body = "\n".join(lines[current_start - 1:end_line])
                functions.append(CFunction(name=current_fn_name, body=body,
                                           start_line=current_start, end_line=end_line))
                current_fn_name = None
                current_start = None

    return CFile(path=path, functions=functions, raw_source=src)
