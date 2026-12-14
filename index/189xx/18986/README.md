# 18986: Inconsistencies for expand_func and .expand for binomial

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18986](https://github.com/sympy/sympy/issues/18986) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-03-28 |
| **Updated** | 2020-03-30 |

## Body

```
>>> binomial(n,n)
binomial(n, n)
>>> binomial(n,n-3).expand(func=True)
n**3/6 - n**2/2 + n/3
>>> binomial(2*n,n-3).expand(func=True)
binomial(2*n, n - 3)
>>> expand_func(binomial(n,n-3))
n*(n - 2)*(n - 1)/6
>>> expand_func(binomial(2*n,n-3))
binomial(2*n, n - 3)
```
@sylee957 @czgdp1807 @smichr  is this normal ?

