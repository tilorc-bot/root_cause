# 22979: Fourier Integral doesn't evaluate f(x) = 1 / x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22979](https://github.com/sympy/sympy/issues/22979) |
| **State** | open |
| **Labels** | `integrals.transforms` |
| **Opened** | 2022-02-01 |
| **Updated** | 2022-02-02 |

## Body

SymPy does not appear to be evaluating the Fourier transform of 1/x
```python
>>> from sympy import *
>>> x, k = var('x k')
>>> fourier_transform(1/x, x, k)
FourierTransform(1/x, x, k)
```

Whereas Wolfram Alpha gets an [answer](https://www.wolframalpha.com/input/?i=Fourier+transform+calculator&assumption=%7B%22F%22%2C+%22FourierTransformCalculator%22%2C+%22transformfunction%22%7D+-%3E%221%2Fx%22&assumption=%7B%22F%22%2C+%22FourierTransformCalculator%22%2C+%22variable1%22%7D+-%3E%22x%22&assumption=%7B%22F%22%2C+%22FourierTransformCalculator%22%2C+%22variable2%22%7D+-%3E%22k%22) that is the negative of the Fourier transform expressed in terms of angular frequency according to [Wikipedia](https://en.wikipedia.org/wiki/Fourier_transform#Square-integrable_functions,_one-dimensional).

What is the expected behavior of `sympy.fourier_transform`? Why doesn't it evaluate the integral?
