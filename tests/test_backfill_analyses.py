import json
import shutil
import subprocess
import sys

from conftest import FIXTURES, TOOLS, commit_all, git

from backfill_analyses import main, recover
from tables import validate

RUN = {"id": "101-20261215-120000", "issue": 101, "format": 1,
       "steps": {"triage": {"model": "m", "effort": "high", "prompt": "p", "seconds": None, "tokens": None}},
       "codex": "codex-cli 1", "image": None, "python": None, "pipeline_commit": None, "sympy_commit": "0" * 40,
       "cache_commit": None, "date": "2026-12-15"}
LATER = dict(RUN, id="101-20261216-120000", date="2026-12-16")
OTHER = dict(RUN, id="105-20261215-130000", issue=105)


def publish(root, run, source):
    """A publication as before analyses/: the entry folder replaced and the run line appended, in one commit."""
    dest = root / "entries" / str(run["issue"])
    if dest.exists():
        shutil.rmtree(dest)
    shutil.copytree(FIXTURES / source, dest)
    with open(root / "runs.jsonl", "a") as f:
        f.write(json.dumps(run) + "\n")
    commit_all(root, f"Entry for issue {run['issue']}")


def catalogue(tmp_path):
    root = tmp_path / "cat"
    (root / "entries").mkdir(parents=True)
    (root / "runs.jsonl").write_text("")
    (root / "measurements.jsonl").write_text("")
    git(root, "init", "-q")
    commit_all(root, "base")
    publish(root, RUN, "104")  # 101 analysed as cannot-reproduce, then as not a bug report
    publish(root, OTHER, "105")
    (root / "README.md").write_text("x")
    commit_all(root, "something else")
    publish(root, LATER, "101")
    return root


def test_backfill(tmp_path, capsys):
    root = catalogue(tmp_path)
    assert validate(root) != []
    assert main(["--root", str(root), "--check"]) == 1  # nothing written yet
    assert main(["--root", str(root)]) == 0
    first = root / "analyses" / "101" / RUN["id"]
    assert json.loads((first / "triage.json").read_text())["verdict"] == "cannot-reproduce"
    assert (first / "triage.json").read_bytes() == (FIXTURES / "104" / "triage.json").read_bytes()
    assert (first / "run.json").read_text() == json.dumps(RUN) + "\n"
    assert (root / "entries" / "101" / "run.json").read_text() == json.dumps(LATER) + "\n"
    assert validate(root) == []
    capsys.readouterr()
    assert main(["--root", str(root), "--check"]) == 0
    assert capsys.readouterr().out == "3 run(s) recovered, 0 problem(s)\n"
    (first / "repro.py").write_text("print('OK [x]')\n")
    assert main(["--root", str(root), "--check"]) == 1
    assert f"analyses/101/{RUN['id']}/ differs from the entry its run published" in capsys.readouterr().out


def test_unrecoverable_runs_are_reported(tmp_path):
    root = catalogue(tmp_path)
    # A line that no commit appended alone, and a commit that appends two runs of one issue.
    lines = (root / "runs.jsonl").read_text()
    extra = dict(RUN, id="101-20261217-120000")
    later = dict(extra, id="101-20261218-120000")
    (root / "runs.jsonl").write_text(lines + json.dumps(extra) + "\n" + json.dumps(later) + "\n")
    commit_all(root, "two runs at once")
    recovered, problems = recover(root)
    assert sorted(recovered) == [RUN["id"], LATER["id"], "101-20261218-120000", OTHER["id"]]
    assert problems == ["101-20261217-120000: commit " + git(root, "rev-parse", "HEAD")[:10]
                        + " also has a later run of issue 101"]


def test_command_line(tmp_path):
    root = catalogue(tmp_path)
    run = subprocess.run([sys.executable, str(TOOLS / "backfill_analyses.py"), "--root", str(root)],
                         capture_output=True, text=True)
    assert (run.returncode, run.stdout) == (0, "3 run(s) recovered, 0 problem(s)\n")


def test_a_later_publication_keeps_its_run_json(tmp_path, capsys):
    """A run published with its analysis folder and its run.json, here indented while runs.jsonl has the line on one
    line (the same JSON object), is recovered as published, byte for byte: --check finds nothing changed."""
    root = catalogue(tmp_path)
    assert main(["--root", str(root)]) == 0
    commit_all(root, "analyses")
    run = dict(LATER, id="101-20261219-120000", date="2026-12-19")
    pretty = json.dumps(run, indent=2) + "\n"
    shutil.rmtree(root / "entries" / "101")
    shutil.copytree(FIXTURES / "101", root / "entries" / "101")
    (root / "entries" / "101" / "run.json").write_text(pretty)
    shutil.copytree(root / "entries" / "101", root / "analyses" / "101" / run["id"])
    with open(root / "runs.jsonl", "a") as f:
        f.write(json.dumps(run) + "\n")
    commit_all(root, "Entry for issue 101, with its analysis folder")
    assert validate(root) == []
    recovered, problems = recover(root)
    assert problems == [] and recovered[run["id"]][1]["run.json"] == (pretty.encode(), False)
    capsys.readouterr()
    assert main(["--root", str(root), "--check"]) == 0
    assert capsys.readouterr().out == "4 run(s) recovered, 0 problem(s)\n"
