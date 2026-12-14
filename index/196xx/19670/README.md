# 19670: Poly(E**100000000) is slow to create

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19670](https://github.com/sympy/sympy/issues/19670) |
| **State** | open |
| **Labels** | `polys`, `simplify` |
| **Opened** | 2020-06-29 |
| **Updated** | 2020-06-29 |

## Body

On master:

```
In [1]: %time Poly(E**100000000)
Wall time: 22 s

Out[1]: Poly(E**100000000, E, domain='ZZ')

In [1]: %time Poly(E**1000000000)
Takes too much time
```

Therefore, `Poly(E**100000000)` is slow to create.
