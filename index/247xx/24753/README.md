# 24753: solve(And(... looks for imaginary part of an integer treated as extended_real

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24753](https://github.com/sympy/sympy/issues/24753) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2023-02-21 |
| **Updated** | 2023-02-23 |

## Body

Code to generate error (sympy 1.11.1 :
```from sympy import *
x = Symbol('x', integer=True)
solutions = solve(And(-3 <= x + 5, x + 5 <= 8), x)
```

Error message:
/lib/python3.9/site-packages/sympy/solvers/solvers.py:946, in solve(f, *symbols, **flags)
    944 freei = f[i].free_symbols
    945 if freei and all(s.is_extended_real or s.is_imaginary for s in freei):
--> 946     fr, fi = f[i].as_real_imag()
    947     # accept as long as new re, im, arg or atan2 are not introduced
    948     had = f[i].atoms(re, im, arg, atan2)

AttributeError: 'And' object has no attribute 'as_real_imag'.



And when I look at `x.assumptions0`, it has x as 'extended_real': True:

{'integer': True,
 'algebraic': True,
 'infinite': False,
 'imaginary': False,
 'finite': True,
 'irrational': False,
 'extended_real': True,
 'noninteger': False,
 'hermitian': True,
 'rational': True,
 'complex': True,
 'transcendental': False,
 'real': True,
 'commutative': True}
