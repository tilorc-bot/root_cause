# 16982: foo in Set must raise if the answer is not True or False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16982](https://github.com/sympy/sympy/issues/16982) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-06-06 |
| **Updated** | 2019-09-02 |

## Body

This was identified in #16896 by @oscarbenjamin 

The `__contains__` method is used by the `in` operator and must raise if an answer is not True or False. The `__contains__` method in sets **and** the `contains` method call to `_contains`. Although `_contains` can return True, False, None or some other value, `__contains__` must raise an error if the result is not True or False. The `contains` method is free to return True, False, None or a symbolic expression indicating what must be true in order to evaluate.

Since containment of `(1, real)` in `imageset(x, (x, x), S.Reals)` depends on real being 1, the `contains` method could return `Eq(real, 1)` but the `in` operator must raise and error about inability to evaluate definitively.

```
r = var('r', real=True)
s = imageset(x, (x, x), S.Reals)
(1, r) in s should raise
s.contains((1,r)) -> Eq(r, 1) or Contains((1,r), s)
```

