# 6271: KroneckerDelta contains secondquant-specific stuff

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6271](https://github.com/sympy/sympy/issues/6271) |
| **State** | open |
| **Labels** | `Bug`, `Easy to Fix`, `imported`, `physics.quantum` |
| **Opened** | 2012-03-21 |
| **Updated** | 2024-03-31 |

## Body

```
I think it would be better if sympy.functions didn't have any secondquant-specific code. So, secondquant should subclass KroneckerDelta (maybe it's OK to give the subclass the same name?) and all the secondquant methods like is_above_fermi, _get_preferred_index, etc. should be moved there.
```

Original issue for #6271: http://code.google.com/p/sympy/issues/detail?id=3172
Original author: https://code.google.com/u/101272611947379421629/

