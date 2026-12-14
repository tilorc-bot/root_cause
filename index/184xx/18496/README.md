# 18496: diophantine(a**2+b**2-c**2) misses solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18496](https://github.com/sympy/sympy/issues/18496) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2020-01-27 |
| **Updated** | 2023-12-22 |

## Body

`diophantine(a**2+b**2-c**2)` returns `(2*p*q, p**2 - q**2, p**2 + q**2)`. This is [Euclid's formula](https://en.wikipedia.org/wiki/Pythagorean_triple). Without a third parameter, however, it misses solutions like (9, 12, 15). The form suggested at the referenced page multiplies each element by `k`:
```python
>>> p,q,k=(2,1,3);(k*2*p*q, k*(p**2 - q**2), k*(p**2 + q**2))
(12, 9, 15)
```

