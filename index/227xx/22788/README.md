# 22788: RecursionError for unevluated expression in latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22788](https://github.com/sympy/sympy/issues/22788) |
| **State** | open |
| **Labels** | `printing.latex` |
| **Opened** | 2022-01-03 |
| **Updated** | 2022-01-03 |

## Body

`latex(Mul(Pow(Integer(2), Integer(-1), evaluate=False), Add(Integer(1), i, evaluate=False), Add(Integer(1), Pow(i, Integer(-8), evaluate=False), evaluate=False), evaluate=False))`
