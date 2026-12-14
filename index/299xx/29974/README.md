# 29974: Ensure that blacklisted doctests are run elswhere (or run when optional dependencies are installed)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29974](https://github.com/sympy/sympy/issues/29974) |
| **State** | open |
| **Labels** | `Documentation`, `physics.biomechanics` |
| **Opened** | 2026-06-28 |
| **Updated** | 2026-11-12 |

## Body

There are several rst files blacklisted in bin/doctest. It seems it is because they have optional dependencies to run: https://github.com/sympy/sympy/pull/25525/changes but in #29934 there is evidence that those doctests have errors, so maybe they are not being run in CI. I believe I remember another instance of this being mentioned before. We need to check these and make sure CI does run them and that they will run if the optional dependencies are present.
