# 5980: Refactory secondquant to use new quantum modules

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5980](https://github.com/sympy/sympy/issues/5980) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `physics.quantum` |
| **Opened** | 2011-11-29 |
| **Updated** | 2021-11-19 |

## Body

```
The module sympy.physics.secondquant was created before the new stuff in sympy.physics.quantum.  The old secondquant module should be refactored to use the new general stuff (Operator, Ket, Bra, Dagger, etc).  This will be quite difficult as the old design of secondquant relied on many classes knowing about the fermi-level.  All of this logic will need to be moved out of the base classes and put into dedicated functions that handle the fermion case.  This will probably have to be done by ellisonbg and oyvind.
```

Original issue for #5980: http://code.google.com/p/sympy/issues/detail?id=2881
Original author: https://code.google.com/u/110706953761515533762/

