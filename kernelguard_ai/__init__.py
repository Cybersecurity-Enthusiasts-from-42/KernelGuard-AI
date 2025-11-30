"""KernelGuard-AI: AI-assisted static analyzer for kernel-style C code.

This package provides:
- A pluggable rule-based static analysis engine.
- CLI entry points for analyzing C source files.
- Hooks for LLM-based explanation layers.
"""

__all__ = ["config"]
from . import config
