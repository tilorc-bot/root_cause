# 19175: Sympy unable to evaluate integral that wolframalpha does

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19175](https://github.com/sympy/sympy/issues/19175) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-04-23 |
| **Updated** | 2020-04-23 |

## Body

The integral of exp(-x**2) / (1 + exp(x)) is simply evaluated by wolframalpha: https://www.wolframalpha.com/input/?i=integral+of+exp%28-x%5E2%29+%2F+%281+%2B+exp%28x%29%29+for+x+from+-Infinity+to+Infinity
but sympy returns it unevaluated.

It would be nice to add it.
