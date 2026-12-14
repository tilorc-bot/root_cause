# 17483: ValueError solving quartic polynomial (from sift)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17483](https://github.com/sympy/sympy/issues/17483) |
| **State** | open |
| **Labels** | `polys`, `solvers`, `utilities` |
| **Opened** | 2019-08-22 |
| **Updated** | 2022-02-01 |

## Body

While playing around with #17454 and #17482 I found the following:

```
from sympy import *
x = Symbol('x')
s = solve(((pi - x - sqrt(2)*I)**3*(sin(1) + x - sqrt(pi)*I)).expand(), x)
```

leads to 

```
Traceback (most recent call last):

  File "<ipython-input-2-d1e3e67ec6be>", line 2, in <module>
    s = solve(((pi - x - sqrt(2)*I)**3*(sin(1) + x - sqrt(pi)*I)).expand(), x)

  File "/nobackup/data/sympy/sympy/solvers/solvers.py", line 1171, in solve
    solution = _solve(f[0], *symbols, **flags)

  File "/nobackup/data/sympy/sympy/solvers/solvers.py", line 1657, in _solve
    soln = roots(poly, **solvers)

  File "/nobackup/data/sympy/sympy/polys/polyroots.py", line 1017, in roots
    for currentroot in _try_decompose(f):

  File "/nobackup/data/sympy/sympy/polys/polyroots.py", line 915, in _try_decompose
    for currentroot in _try_heuristics(factors[0]):

  File "/nobackup/data/sympy/sympy/polys/polyroots.py", line 961, in _try_heuristics
    result += roots_quartic(f)

  File "/nobackup/data/sympy/sympy/polys/polyroots.py", line 322, in roots_quartic
    sols = _roots_quartic_euler(e, f, g, aon4)

  File "/nobackup/data/sympy/sympy/polys/polyroots.py", line 228, in _roots_quartic_euler
    xsols = list(roots(Poly(eq, x), cubics=False).keys())

  File "/nobackup/data/sympy/sympy/polys/polyroots.py", line 1003, in roots
    res = to_rational_coeffs(f)

  File "/nobackup/data/sympy/sympy/polys/polytools.py", line 6153, in to_rational_coeffs
    r = _try_translate(f, f1)

  File "/nobackup/data/sympy/sympy/polys/polytools.py", line 6121, in _try_translate
    c1, c2 = sift(args, lambda z: z.is_rational, binary=True)

  File "/nobackup/data/sympy/sympy/utilities/iterables.py", line 706, in sift
    raise ValueError('keyfunc gave non-binary output')

ValueError: keyfunc gave non-binary output
```

caused by `is_rational` returning `None`. This should be a quite common possible error for `sift`:ing with `is_xx`, so not sure if it should be dealt with in `sift` or in `_try_translate`.

(And, yes, it is a made up example, but not unrealistic.)
