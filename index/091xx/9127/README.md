# 9127: ntheory.AskEvenHandler.Mul is order-dependent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9127](https://github.com/sympy/sympy/issues/9127) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2015-03-12 |
| **Updated** | 2019-03-22 |

## Body

`ask(Q.even(x*y*(y + z)), Q.integer(x) & Q.integer(y) & Q.odd(z))` is supposed to give `True` (the ability to infer that `y*(y+z)` for odd `z` was introduced in e91f8f00 by @skirpichev).
However, some permutations of `x`, `y`, and `(y + z)` will fail because the code will not recognize that `y` and `(y + z)` combine in a relevant fashion if it sees `x` between the two.

Fixing this would require checking all combinations of two terms.
That's O(N^2) for N = number of terms.
So either N needs to be limited, or the list of term combinations to check would need to exclude those that cannot contribute to the answer.

