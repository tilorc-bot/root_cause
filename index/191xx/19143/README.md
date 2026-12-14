# 19143: handling symbolic zeros (and +/-oo)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19143](https://github.com/sympy/sympy/issues/19143) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2020-04-17 |
| **Updated** | 2020-04-19 |

## Body

Like `signsimp` perhaps there should be a routine like `explicit_zero` that replaces symbols with `zero=True` with the value of zero. Otherwise this singleton can create [corner cases](https://github.com/sympy/sympy/pull/18960#issuecomment-615386696) as in

```
>>> j = Symbol('j', zero=True)
>>> (4**j).equals(1)
False
>>> (4**j).is_constant
False
```

Is there really a good reason to not allow a zero=True (and perhaps `extended_positive=infinite=True` and `extended_negative=infinite=True` assumption for Symbols?
