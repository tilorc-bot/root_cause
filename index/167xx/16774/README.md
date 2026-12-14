# 16774: square proportion match has no result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16774](https://github.com/sympy/sympy/issues/16774) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-05-03 |
| **Updated** | 2019-05-03 |

## Body

```python
>>> a = Symbol('a')
>>> a1, b1, c1, d1, a2, b2, c2, d2, c, d, k, p, g, q = symbols('a1 b1 c1 d1 a2 b2 c2 d2 c d k p g q', cls=Wild, exclude=[a])
>>> solve = (4*a + 3)/(5*a + 12) - (2*a + 9)/(a + 4)
>>> solve.match((a*a1 + b1)/(a*c1 + d1) + (a*a2 + b2)/(a*c2 + d2))
```
return None result.

P.S. Add this case to unit tests.
