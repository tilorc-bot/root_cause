# 2675: expand_trig can't expand sin(x/2)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2675](https://github.com/sympy/sympy/issues/2675) |
| **State** | open |
| **Labels** | `Enhancement`, `simplify` |
| **Opened** | 2013-12-14 |
| **Updated** | 2021-11-19 |

## Body

``` python
expand_trig(sin(x/2))
```

I would expect this to give the correct formula. But it returns `sin(x/2)`

