import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parent.parent / "tools"
FIXTURES = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(TOOLS))

GIT_IDENTITY = ["-c", "user.name=test", "-c", "user.email=test@example.invalid"]


def git(cwd, *args):
    return subprocess.run(["git", *GIT_IDENTITY, *args], cwd=cwd, check=True, capture_output=True,
                          text=True).stdout.strip()


def commit_all(repo, message="commit"):
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", message)
    return git(repo, "rev-parse", "HEAD")


def write_analysis(root, run):
    """What the publisher adds besides the entry and the run line: run.json in entries/<issue>/ and a copy of the
    entry as analyses/<issue>/<run id>/."""
    entry = Path(root) / "entries" / str(run["issue"])
    (entry / "run.json").write_text(json.dumps(run) + "\n")
    shutil.copytree(entry, Path(root) / "analyses" / str(run["issue"]) / run["id"])


@pytest.fixture
def entry(tmp_path):
    """Return a function that copies a fixture entry into tmp_path and returns its path."""
    def copy(name, as_name=None):
        dest = tmp_path / "entries" / (as_name or name)
        shutil.copytree(FIXTURES / name, dest)
        return dest
    return copy


@pytest.fixture
def sympy_tree(tmp_path):
    """The fake SymPy as a plain source tree (no .git)."""
    dest = tmp_path / "plain-sympy"
    shutil.copytree(FIXTURES / "fake_sympy", dest)
    return dest


@pytest.fixture
def sympy_git(tmp_path):
    """The fake SymPy as a git checkout with one commit."""
    dest = tmp_path / "git-sympy"
    shutil.copytree(FIXTURES / "fake_sympy", dest)
    git(dest, "init", "-q")
    commit_all(dest, "fake sympy")
    return dest
