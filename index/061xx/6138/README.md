# 6138: Results of FockStateFermion[Bra,Ket] are system dependent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6138](https://github.com/sympy/sympy/issues/6138) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `physics.quantum` |
| **Opened** | 2012-02-02 |
| **Updated** | 2021-11-19 |

## Body

```
>>> from sympy.physics.secondquant import FKet, FBra

>> FKet([1, 2]) # gives
-FockStateFermionKet((2, 1)) or 
FockStateFermionKet((1, 2))

>> FBra([1, 2]) # gives
-FockStateFermionBra((2, 1)) or 
FockStateFermionBra((1, 2))

(I thought I had made this report but didn't find it. I know things in the physics module are in flux, but this is something that might be addressed, too.)
```

Original issue for #6138: http://code.google.com/p/sympy/issues/detail?id=3039
Original author: https://code.google.com/u/117933771799683895267/

