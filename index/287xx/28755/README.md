# 28755: Fourier series constant a0 coefficient definition is inconsistent with implementation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28755](https://github.com/sympy/sympy/issues/28755) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2025-12-12 |
| **Updated** | 2026-04-10 |

## Body

A small documentation issue with respect to the definition of constant term a0 in the Fourier series in [fourier_series](https://docs.sympy.org/latest/modules/series/fourier.html#sympy.series.fourier.fourier_series) docstring

The series is defined as:

$$\frac{a_0}{2} + \sum_{n=1}^{\infty} (a_n \cos(\frac{2n \pi x}{L}) + b_n \sin(\frac{2n \pi x}{L}))$$

so that the constant term a0 is defined as twice the function average:

$$a_0 = \frac{2}{L} \int_{a}^{b}{f(x) dx}$$

However, when accessing the parameter `.a0` of the series, ones gets the average.

Minimal code proof:

```python
from sympy import symbols, fourier_series, pi, Piecewise, And
t = symbols('t')

# square wave between 0 and 2. average is 1.
y_sq = Piecewise((2, And(t>=-pi/2, t<=pi/2)), (0, True))

f1 = fourier_series(y_sq, (t, -pi, pi))

f1.a0
```

returns 1

Indeed, the a0 coefficient is computed along the cosine terms in [fourier_cos_seq](https://github.com/sympy/sympy/blob/master/sympy/series/fourier.py#L27), which should return the "doubled a0" coefficient per definition. However, the, 0th term is specifically extracted and halved.

Two potential solutions:

1. breaking change: do not halve the a0 term to match the doc
2. non breaking change: update the doc to reflect the implementation

As for scientific references, in the English Wikipedia page, I only found the "a0=average" definition, but the French pages indeed mentions the two alternative definitions ([Première convention](https://fr.wikipedia.org/wiki/S%C3%A9rie_de_Fourier#Premi%C3%A8re_convention) vs [Convention alternative](https://fr.wikipedia.org/wiki/S%C3%A9rie_de_Fourier#Convention_alternative))

I suppose that solution two is preferable. The only downside is that the generic formula for an coefficients with n≠ 0 is wrong for n=0...

If this is agreed, I should be able to do a PR.
