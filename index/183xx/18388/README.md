# 18388: Sum over Piecewise, simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18388](https://github.com/sympy/sympy/issues/18388) |
| **State** | open |
| **Labels** | `concrete`, `functions.elementary.piecewise` |
| **Opened** | 2020-01-19 |
| **Updated** | 2020-03-07 |

## Body

I have:

    n = Symbol("n", integer=True, negative=False)
    i = Symbol("i", integer=True, negative=False)

I expect these possible simplifications:

* `Sum(Piecewise((1, Eq(i, 0)), (0, True)), (i, 0, n))` should simplify to `1`.
* `Sum(Piecewise((2, Eq(i, 0)), (1, True)), (i, 0, n))` should simplify to `2 + n`.

SymPy does not do that.

