# 25405: Can't compute integral of sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25405](https://github.com/sympy/sympy/issues/25405) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-07-21 |
| **Updated** | 2023-07-25 |

## Body

I am trying to compute the integral of a sum.
However, the following code doesn't work (sympy 1.12)

```python
import sympy as sp
t = sp.Symbol("t")
n = sp.Symbol("n", integer=True, positive=True)
sum_term = sp.Sum(sp.exp(-(n*sp.pi)**2 * t), (n, 1, sp.oo))
sp.integrate(sum_term, (t, 0, t)).doit()
```

Produces:
```Integral(Sum(exp(-pi**2*n**2*t), (n, 1, oo)), (t, 0, t))```

However, the sum of the integral can be computed:

```python
import sympy as sp
t = sp.Symbol("t")
n = sp.Symbol("n", integer=True, positive=True)
sum_term = sp.Sum(sp.integrate(sp.exp(-(n*sp.pi)**2 * t), (t, 0, t)), (n, 1, sp.oo)).doit()
sum_term
```

Produces:

```
Sum(1/(pi**2*n**2) - exp(-pi**2*n**2*t)/(pi**2*n**2), (n, 1, oo))
```


I would like not having to manually distribute the integral in the sum. Any idea?

