# 16763: Key Invariance not ensured

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16763](https://github.com/sympy/sympy/issues/16763) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2019-05-01 |
| **Updated** | 2019-05-07 |

## Body

"Every well-formed SymPy expression must either have empty args or satisfy expr == expr.func(*expr.args)."
However, 
following returns false. 
    expr = r"(90-1)*2"
    sym = latex2sympy(expr)
    sym2 = sym.func(*sym.args)
    print sym == sym2 // false

What is well-formed anyway?
