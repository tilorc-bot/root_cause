# 9169: refine_root - incorrect result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9169](https://github.com/sympy/sympy/issues/9169) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2015-03-18 |
| **Updated** | 2019-03-22 |

## Body

```
>>> refine_root(x**2-1, 0, 0)
(0, 0)
```

code block: https://github.com/sympy/sympy/blob/master/sympy/polys/rootisolation.py#L262

```
>>> refine_root(x, -1, 1)
ValueError: can't refine a real root in (-1, 1)
```

code block: https://github.com/sympy/sympy/blob/master/sympy/polys/rootisolation.py#L274

