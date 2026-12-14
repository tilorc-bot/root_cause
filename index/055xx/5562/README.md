# 5562: gcd and gcdex fails(misguides) in case of decimal representation of integers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5562](https://github.com/sympy/sympy/issues/5562) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys` |
| **Opened** | 2011-06-09 |
| **Updated** | 2026-08-24 |

## Body

gcd gives wrong answer and gcdex fails to compute.
```
    In [31]: gcd(62.0,10)
    Out[31]: 1

    In [33]: gcdex(62.0,10)
    ---------------------------------------------------------------------------
    ComputationFailed                         Traceback (most recent call last)

    /home/hector/Workstation/sympy/sympy/polys/<ipython console> in <module>()

    /home/hector/Workstation/sympy/sympy/polys/sympy/polys/polytools.pyc in 
    gcdex(f,g, *gens, **args)

    ComputationFailed: gcdex(62.0000000000000, 10) failed without generators
```

Instead of this wrong answers, we can have an error message displayed if float can't be converted into integer and if it can be, it gives the right answer.
I will work on this but would like to hear if anyone got any idea of fixing this issue.

Original issue for #5562: http://code.google.com/p/sympy/issues/detail?id=2463
Original author: https://code.google.com/u/113469880675233906987/
Original owner: https://code.google.com/u/113469880675233906987/

