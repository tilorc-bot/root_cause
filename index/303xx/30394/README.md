# 30394: Docs build fails when the SciPy intersphinx inventory cannot be fetched

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30394](https://github.com/sympy/sympy/issues/30394) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-02 |
| **Updated** | 2026-09-03 |

## Body

The "Build Docs" job (and the CircleCI docs preview) fails whenever `docs.scipy.org` is slow to answer, independently of the changes in the PR.

Is this a temporary issue or has SciPy made a permanent change?
