# 16777: allow for unevaluated Order expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16777](https://github.com/sympy/sympy/issues/16777) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2019-05-06 |
| **Updated** | 2019-05-06 |

## Body

from [here](https://stackoverflow.com/questions/55998251/how-to-make-sympy-print-o2n-instead-of-oexpnlog2/55998434#55998434)

    >>> o = O(2**n, (n, oo))
    >>> Function("O")(*map(simplify,o.args))
    O(2**n, (n, oo))
    >>> o.func(*map(simplify, o.args), evaluate=False)
    O(exp(n*log(2)))

It looks like O is coded to always show the expression in a particular form -- in this case as `exp` -- but one might prefer a different representation and it doesn't appear possible to do that.

