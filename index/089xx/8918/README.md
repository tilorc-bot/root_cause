# 8918: integrate 1/x wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8918](https://github.com/sympy/sympy/issues/8918) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-01-31 |
| **Updated** | 2018-02-06 |

## Body

Sympy Version 0.7.5

```
> import sympy as sp
> x = sp.symbols('x')
> sp.integrate(1/x,x)

log(x)

> sp.integrate(1/(1-x),x)

-log(x-1)
```

Expected answers:

```
log(abs(x))+c # first case
-log(abs(1-x))+c # second case
```

The expected answer should always be real (except I suppose at x=1), where-as the sympy output has regions of complex results. It also seems to miss the constant of integration at the end, but I suppose that is the way sp.integrate is designed to work since it misses it on all my integrals? (perhaps I'm missing a setting somewhere?)

Interestingly, if I give it bounds sympy gives me the correct answer:

```
> sp.integrate(1/(1-x),(x,-1,0))

log(2)

> sp.integrate(1/(1-x),(x,2,3))

-log(2)
```

edit: bounded integral is always right, I just had a derp moment and thought the "smaller absolute bound" was the lower limit.

