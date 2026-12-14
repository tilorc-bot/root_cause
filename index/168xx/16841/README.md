# 16841: method to compute Integral(f(x), g(x))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16841](https://github.com/sympy/sympy/issues/16841) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2019-05-15 |
| **Updated** | 2020-03-21 |

## Body

Instantiation gets messy if we try to detect `Integral(f(x), g(x))` in general. Perhaps a method like `transform` -- named `weight`? -- could be added so `Integral(f(x), x).weight(g(x))` would give `Integral(f(x)*g(x).diff(x), x)`.


