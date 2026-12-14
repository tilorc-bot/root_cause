# 19873: Implicit asumptions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19873](https://github.com/sympy/sympy/issues/19873) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-08-01 |
| **Updated** | 2026-11-02 |

## Body

`acos(2).is_complex` gives `None`. `acos(2).evalf().is_complex` gives `True`.
