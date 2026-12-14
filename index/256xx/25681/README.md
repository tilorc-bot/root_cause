# 25681: Issues with limits while using `abs` function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25681](https://github.com/sympy/sympy/issues/25681) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2023-09-14 |
| **Updated** | 2023-10-03 |

## Body

```
>>> expr = x/abs(sqrt(x**2 - 1))
>>> pprint(expr)
      x
─────────────
│   ________│
│  ╱  2     │
│╲╱  x  - 1 │
>>> limit(expr, x, 1, '+')   # correct
oo
>>> limit(expr, x, -1, '-')   # correct
-oo
>>> limit(expr, x, -1, '+')   # expected -oo
oo
>>> limit(expr, x, 1, '-')   # expected oo
-oo
```


