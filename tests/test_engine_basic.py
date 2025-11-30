from kernelguard_ai.analyzer import Analyzer
from pathlib import Path


def test_analyzer_finds_issues():
    sample = Path(__file__).parent.parent / "examples" / "sample_kernel.c"
    a = Analyzer()
    report = a.analyze_file(str(sample))
    # Expect at least one memory and one concurrency issue
    ids = {i.rule_id for i in report.issues}
    assert "MEM001" in ids
    assert "MEM002" in ids
    assert "CONC001" in ids
