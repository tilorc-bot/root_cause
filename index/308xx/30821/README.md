# 30821: Evaluate high-order derivatives at a point using Taylor-mode automatic differentiation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30821](https://github.com/sympy/sympy/issues/30821) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-24 |
| **Updated** | 2026-10-24 |

## Body

The following expressions could use **truncated Taylor arithmetic** to calculate the derivative directly at the specified point, without first constructing `Derivative(f, (x, 30)).doit()`.

```python
from sympy import symbols, sqrt, Derivative, Subs

x = symbols('x')
f = sqrt(1 + x**2)

Subs(Derivative(f, (x, 30)), x, 2).doit()  # symbolic derivative
Subs(Derivative(f, (x, 30)), x, 2).evalf(50)  # doit followed by evaluation
Derivative(f, (x, 30)).doit_numerically(2) # numerical evaluation (*)
----
(*) stopgap until we have Derivative at a point...but with Subs, we do.
```


By evaluating `f` as a truncated Taylor polynomial around `x = 2`, the 30th derivative can be obtained by multiplying the coefficient of degree 30 by `30!`, without symbolic differentiation.

SymPy's `ring_series` module already provides much of the necessary polynomial arithmetic. This approach could support both exact evaluation (`doit`) and arbitrary-precision numerical evaluation (`evalf`), while extending `doit_numerically`, which currently supports only first-order derivatives.

In a [high-order differentiation example](https://stackoverflow.com/questions/79945704/higher-order-derivatives-20-with-sympy-give-wrong-results), constructing the 16th symbolic derivative had not completed after a minute, while truncated Taylor arithmetic computed derivatives through order 30 in about a second.

Related to #4719, which discusses representing derivatives at a point. The necessary interfaces already exist; this proposal concerns their efficient evaluation.

----

Here's the difference using the expression from the SO issue cited above:

```python
>>> from sympy import *
>>> from sympy.abc import x, c
>>> from time import time
>>> # arbitrary c for demonstration purposes and using x instead of lambda
>>> f = (x*sqrt(7 + 9/(c**2/x**2 - 5) + 5/(-c**2/x**2 + 6) + 8*x/c)/c).subs(c,10) 
>>> T=time();ok=Subs(Derivative(f,(x,12)),c,10).n(subs={x:2});time()-T  # how long to get f.diff(x,12) evaluated at c=10,x=2
61.85446739196777
>>> ok  # the value
-2600.68025376834
```
Now use Taylor's series
```python
>>> from sympy import Symbol, factorial
>>> from sympy.abc import t
>>> g = f.subs(x, 2 + t})
>>> s = g.series(t, 0, 13)
>>> a12 = s.coeff(t, 12)
>>> (factorial(12)*a12).n()
-2600.68025376834
```

That just takes a fraction of a second to compute compared to a minute using symbolic construction and then evaluation.

