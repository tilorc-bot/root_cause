# 30094: feature request: `X = Normal('X', 0, 1); x = Symbol('x', real=True); density(Abs(X))(x)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30094](https://github.com/sympy/sympy/issues/30094) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-18 |
| **Updated** | 2026-12-12 |

## Body

sympy commit hash: c0a595d78fb2a2c4b0dfa7f2ee720fde84918c6c
python version: 3.12.3
OS: Ubuntu 24.04.4 LTS

```python
In [1]: from sympy.stats import Normal, density

In [2]: X = Normal('X', 0, 1)

In [3]: x = Symbol('x', real=True)

In [4]: density(Abs(X))(x)
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
Cell In[4], line 1
----> 1 density(Abs(X))(x)

File ~/sympy/sympy/stats/rv.py:946, in density(expr, condition, evaluate, numsamples, **kwargs)
    942 if numsamples:
    943     return sampling_density(expr, condition, numsamples=numsamples,
    944             **kwargs)
--> 946 return Density(expr, condition).doit(evaluate=evaluate, **kwargs)

File ~/sympy/sympy/stats/rv.py:893, in Density.doit(self, evaluate, **kwargs)
    891 if isinstance(pspace(expr), CompoundPSpace):
    892     kwargs['compound_evaluate'] = evaluate
--> 893 result = pspace(expr).compute_density(expr, **kwargs)
    895 if evaluate and hasattr(result, 'doit'):
    896     return result.doit()

File ~/sympy/sympy/stats/crv.py:539, in SingleContinuousPSpace.compute_density(self, expr, **kwargs)
    537         gs = gs.args[1]
    538 if not gs.is_FiniteSet:
--> 539     raise ValueError("Can not solve %s for %s" % (expr, self.value))
    540 fx = self.compute_density(self.value)
    541 fy = sum(fx(g) * abs(g.diff(y)) for g in gs)

ValueError: Can not solve Abs(X) for X
```

expected result:

```python
Piecewise((sqrt(2 / pi) * exp(-(x**2) / 2), x >= 0), (0, True))
```

