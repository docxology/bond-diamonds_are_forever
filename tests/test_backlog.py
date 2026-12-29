"""Check the evidence for the closed cycle and satellite documentation tasks."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_completed_items_link_to_their_evidence() -> None:
    todo = (ROOT / "TODO.md").read_text(encoding="utf-8")
    backlog = todo.split("## Open work", 1)[1].split("\n## ", 1)[0]
    assert not re.search(r"^#### (C3|D2)\b", backlog, re.MULTILINE)

    fixes = todo.split("### Findings fixed", 1)[1]
    for target in ("tests/test_casino_network.py", "tests/PATTERNS.md#validation-branch"):
        assert f"]({target})" in fixes
        path, _, anchor = target.partition("#")
        evidence = (ROOT / path).read_text(encoding="utf-8")
        if anchor:
            assert f"## {anchor.replace('-', ' ')}" in evidence.lower()
        else:
            assert "def test_a_circuit_reentering_a_shared_done_node_is_not_lost(" in evidence
