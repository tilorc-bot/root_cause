# 18389: Eq/Equality and Ge/GreaterThan integer expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18389](https://github.com/sympy/sympy/issues/18389) |
| **State** | open |
| **Labels** | `core`, `sets`, `simplify` |
| **Opened** | 2020-01-19 |
| **Updated** | 2020-01-20 |

## Body

I have this SymPy code:

    n = Symbol("n", integer=True)
    expr = Eq(n, 0) | (n >= 1)

I would expect that `expr.simplify()` results in `n >= 0` but it does not.
How can I make this simplification work?

