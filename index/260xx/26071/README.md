# 26071: Definite integral error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26071](https://github.com/sympy/sympy/issues/26071) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite`, `integrals.meijerg` |
| **Opened** | 2024-01-13 |
| **Updated** | 2024-01-16 |

## Body

Sympy version 1.12, Python version 3.10.12 (Working on Google Colab)

Definite integral error

c0 = integrate((0.5 - t) * Heaviside(t-0.5), (t, 0, 0.5))

evaluates to 0.125, but must be zero. 

