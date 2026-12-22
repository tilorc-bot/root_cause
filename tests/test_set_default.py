import json
import subprocess
import sys

from conftest import TOOLS
from test_tables import RUN, RUN2, make_catalogue

from set_default import set_default
from tables import current_runs, validate


def test_set_default(tmp_path):
    root = make_catalogue(tmp_path / "cat", [RUN, RUN2], [], [31760])
    (root / "analyses" / "31760" / RUN["id"] / "triage.json").write_text(
        json.dumps({"verdict": "unclear", "reason": "first"}))
    assert set_default(root, 31760, RUN["id"]) == f"entries/31760/ is now the analysis of run {RUN['id']}"
    assert json.loads((root / "entries" / "31760" / "triage.json").read_text())["reason"] == "first"
    assert validate(root) == [] and current_runs([RUN, RUN2], root) == {31760: RUN["id"]}
    assert set_default(root, 31760, RUN["id"]) == f"entries/31760/ already is the analysis of run {RUN['id']}"
    tool = [sys.executable, str(TOOLS / "set_default.py"), "--root", str(root)]
    r = subprocess.run([*tool, "31760", RUN2["id"]], capture_output=True, text=True)
    assert (r.returncode, r.stdout) == (0, f"entries/31760/ is now the analysis of run {RUN2['id']}\n")
    r = subprocess.run([*tool, "5", RUN2["id"]], capture_output=True, text=True)
    assert (r.returncode, r.stdout) == (1, f"{RUN2['id']} is not a run of issue 5 in runs.jsonl\n")
    (root / "analyses" / "31760" / RUN["id"] / "triage.json").unlink()
    (root / "analyses" / "31760" / RUN["id"] / "run.json").unlink()
    (root / "analyses" / "31760" / RUN["id"]).rmdir()
    r = subprocess.run([*tool, "31760", RUN["id"]], capture_output=True, text=True)
    assert (r.returncode, r.stdout) == (1, f"analyses/31760/{RUN['id']}/ does not exist\n")
