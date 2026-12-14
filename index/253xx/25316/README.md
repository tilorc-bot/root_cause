# 25316: Can't compute roots of y**3 - 6*y**2 + 11.25*y-6.25

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25316](https://github.com/sympy/sympy/issues/25316) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-03 |
| **Updated** | 2023-07-03 |

## Body

When calculating the roots of `y**3 - 6*y**2 + 11.25*y-6.25`, sympy throws the error:

```
Traceback (most recent call last):
  File "/home/censored/.local/lib/python3.10/site-packages/sympy/polys/polytools.py", line 3695, in nroots
    roots = mpmath.polyroots(coeffs, maxsteps=maxsteps,
  File "/home/censored/.local/lib/python3.10/site-packages/mpmath/calculus/polynomials.py", line 196, in polyroots
    raise ctx.NoConvergence("Didn't converge in maxsteps=%d steps." \
mpmath.libmp.libhyper.NoConvergence: Didn't converge in maxsteps=50 steps.

During handling of the above exception, another exception occurred:


Traceback (most recent call last):
  File "/home/censored/.local/lib/python3.10/site-packages/sympy/polys/polytools.py", line 3705, in nroots
    roots = mpmath.polyroots(coeffs, maxsteps=maxsteps,
  File "/home/censored/.local/lib/python3.10/site-packages/mpmath/calculus/polynomials.py", line 196, in polyroots
    raise ctx.NoConvergence("Didn't converge in maxsteps=%d steps." \
mpmath.libmp.libhyper.NoConvergence: Didn't converge in maxsteps=50 steps.

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/home/censored/.local/lib/python3.10/site-packages/sympy/polys/polyroots.py", line 1086, in roots
    for r in f.nroots():
  File "/home/censored/.local/lib/python3.10/site-packages/sympy/polys/polytools.py", line 3710, in nroots
    raise NoConvergence(
mpmath.libmp.libhyper.NoConvergence: convergence to root failed; try n < 15 or maxsteps > 50
```
