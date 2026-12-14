# 26363: Support XDG Base directory spec

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26363](https://github.com/sympy/sympy/issues/26363) |
| **State** | open |
| **Labels** | `interactive` |
| **Opened** | 2024-03-16 |
| **Updated** | 2026-05-27 |

## Body

According to [XDG base directory specification](https://specifications.freedesktop.org/basedir-spec/basedir-spec-latest.html), `isympy` should store history in `$XDG_STATE_HOME/sympy/history` instead of `$HOME/.sympy-history`
