"""The web game must give the same answers as the Python models it was exported from."""

import json
import shutil
import subprocess
from pathlib import Path

import pytest
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize

ROOT = Path(__file__).resolve().parents[1]
pytestmark = pytest.mark.skipif(shutil.which("node") is None, reason="needs Node.js")


def run_js(expression: str):
    code = f"""
      import {{ readFileSync }} from "node:fs";
      const js = readFileSync("docs/play/model.js", "utf8");
      const m = await import("data:text/javascript," + encodeURIComponent(js));
      const data = JSON.parse(readFileSync("docs/play/data.json", "utf8"));
      console.log(JSON.stringify({expression}));
    """
    done = subprocess.run(
        ["node", "--input-type=module", "-e", code],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(done.stdout)


def test_text_classifier_matches_scikit_learn():
    cases = json.loads((ROOT / "tests" / "text_model_cases.json").read_text())
    texts = json.dumps([c["text"] for c in cases])
    got = run_js(f"{texts}.map((t) => m.classify(t, data.tiktok).probability)")
    assert got == pytest.approx([c["probability"] for c in cases], abs=1e-3)


def test_sample_size_matches_statsmodels():
    effect = proportion_effectsize(0.387, 0.387 * 0.9)
    expected = NormalIndPower().solve_power(effect, power=0.8, alpha=0.05)
    assert run_js("m.sampleSize(0.387, 0.1)") == pytest.approx(expected, abs=2)


def test_never_deciding_scores_a_quarter():
    assert run_js("m.brier([{ p: 0.5, ship: true }, { p: 0.5, ship: false }])") == 0.25


def test_single_trip_average_is_the_answer():
    assert run_js("m.leakyAverage(9, 3, 1)") == 9
