# 20275: Error when computing eigenvals of DFT(5)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20275](https://github.com/sympy/sympy/issues/20275) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-10-16 |
| **Updated** | 2020-10-17 |

## Body

```
>>> DFT(5).as_explicit().eigenvals()
Traceback (most recent call last):

  File "<ipython-input-27-9e544e483ef5>", line 1, in <module>
    DFT(5).as_explicit().eigenvals()

  File "C:\Users\Oscar\sympy\sympy\matrices\matrices.py", line 368, in eigenvals
    return _eigenvals(self, error_when_incomplete=error_when_incomplete, **flags)

  File "C:\Users\Oscar\sympy\sympy\matrices\eigen.py", line 177, in _eigenvals
    **flags)

  File "C:\Users\Oscar\sympy\sympy\matrices\eigen.py", line 227, in _eigenvals_dict
    .format(block))

MatrixError: Could not compute eigenvalues for Matrix([[sqrt(5)/5, sqrt(5)/5, sqrt(5)/5, sqrt(5)/5, sqrt(5)/5], [sqrt(5)/5, sqrt(5)*exp(-2*I*pi/5)/5, sqrt(5)*exp(-4*I*pi/5)/5, sqrt(5)*exp(4*I*pi/5)/5, sqrt(5)*exp(2*I*pi/5)/5], [sqrt(5)/5, sqrt(5)*exp(-4*I*pi/5)/5, sqrt(5)*exp(2*I*pi/5)/5, sqrt(5)*exp(-2*I*pi/5)/5, sqrt(5)*exp(4*I*pi/5)/5], [sqrt(5)/5, sqrt(5)*exp(4*I*pi/5)/5, sqrt(5)*exp(-2*I*pi/5)/5, sqrt(5)*exp(2*I*pi/5)/5, sqrt(5)*exp(-4*I*pi/5)/5], [sqrt(5)/5, sqrt(5)*exp(2*I*pi/5)/5, sqrt(5)*exp(4*I*pi/5)/5, sqrt(5)*exp(-4*I*pi/5)/5, sqrt(5)*exp(-2*I*pi/5)/5]]). if you see this error, please report to SymPy issue tracker.
```
