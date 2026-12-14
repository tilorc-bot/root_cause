# 19889: Latex with evaluate=False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19889](https://github.com/sympy/sympy/issues/19889) |
| **State** | open |
| **Labels** | `printing`, `printing.latex`, `printing.pretty`, `unevaluated` |
| **Opened** | 2020-08-05 |
| **Updated** | 2021-12-31 |

## Body

`latex(Add(-5, Mul(-1, -1, evaluate=False), evaluate=False))` gives `-5--1`, but should give `-5+(-1)(-1)`.
