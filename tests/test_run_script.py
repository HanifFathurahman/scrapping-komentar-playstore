import os
import subprocess
from pathlib import Path


REPO = Path(__file__).resolve().parents[1]
RUN_SH = REPO / "run.sh"


def test_run_script_is_executable():
    assert RUN_SH.exists()
    assert os.access(RUN_SH, os.X_OK)


def test_run_script_help_points_to_prompt_ui_entrypoint():
    result = subprocess.run(
        ["bash", str(RUN_SH), "--help"],
        cwd=REPO,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=True,
    )

    assert "bash run.sh" in result.stdout
    assert "Scraping Komentar PlayStore" in result.stdout
    assert "5000" in result.stdout
    assert "./run.sh com.whatsapp" not in result.stdout
