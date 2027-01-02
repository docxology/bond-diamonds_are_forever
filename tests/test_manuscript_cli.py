"""Command-line regression tests for the manuscript renderer."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_render_rejects_unsupported_formats_before_writing(tmp_path: Path) -> None:
    output = tmp_path / "rendered"
    result = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts/render_manuscript.py"),
            "--formats",
            "md,hmtl",
            "--output-dir",
            str(output),
        ],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 2, result.stderr
    assert "unsupported manuscript formats: hmtl" in result.stderr
    assert not result.stdout
    assert not output.exists()
