# 14183: resultant gives inconsistent answers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14183](https://github.com/sympy/sympy/issues/14183) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-02-13 |
| **Updated** | 2019-02-26 |

## Body

```
>>> n = symbols('n', positive=True, integer=True)
>>> resultant(x**3 + 1, x**3)
-1
>>> resultant(x**10 + 1, x**10)
1
>>> resultant(x**n + 1, x**n)
-1
>>> resultant(x**(2*n) + 1, x**(2*n))
1
>>> resultant(x**(2*n + 1) + 1, x**(2*n + 1))
-x**(2*n)
```




