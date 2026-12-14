# 27087: Q.positive and Q.negative are not symmetric

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27087](https://github.com/sympy/sympy/issues/27087) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2024-09-19 |
| **Updated** | 2024-09-24 |

## Body

When using refine(), Q.positive predicate allows more reductions to happen. Full example:
```
a = symbols("a", real=True, positive=True)
k, x = symbols("k x", real=True)

with sp.assuming(Q.positive(k)):
    print(sp.refine(integrate(exp(-a*x-I*k*x), (x, 0, sp.oo))))
    print(sp.refine(integrate(exp(-a*x+I*k*x), (x, 0, sp.oo))))

with sp.assuming(Q.negative(k)):
    print(sp.refine(integrate(exp(-a*x-I*k*x), (x, 0, sp.oo))))
    print(sp.refine(integrate(exp(-a*x+I*k*x), (x, 0, sp.oo))))
```
prints:
```
1/(a*(1 + I*k/a))
1/(a*(1 - I*k/a))
Integral(exp(-a*x - I*k*x), (x, 0, oo))
1/(a*(1 - I*k/a))
```

It's also possibly related to the fact that the integral `integrate(exp(-a*x-I*k*x), (x, 0, sp.oo))` cannot be simplified without the assumption on k's sign. Here is what it simplifies to:
`Piecewise((1/(a + I*k), Abs(arg(k) + pi/2) <= pi/2), (Integral(exp(-x*(a + I*k)), (x, 0, oo)), True))`
while it's actually just `1/(a + I*k)` for real k and positive a
