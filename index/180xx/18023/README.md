# 18023: Add IVPSolution to represent solution of initial value problems

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18023](https://github.com/sympy/sympy/issues/18023) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-12-08 |
| **Updated** | 2020-03-12 |

## Body

I wonder if it would be good to add an object that represents the solution of an ODE initial value problem. This would be in some ways analogous to `RootOf` which is used for roots of polynomials that are not expressible analytically.

So e.g. given the ODE `Eq(f(x).diff(x), x)` and initial condition `Eq(f(x), 0)` we can define the object `IVPSolution(t, (Eq(f(x).diff(x), x),), (Eq(f(x), 0))` which mathematically represents `f(t)` where `f` is the solution of the initial value problem. In this example we would have `f(t) = exp(t)` so e.g. `f(1) = E`.

Then we could do
```julia
In [20]: ft = IVPSolution(t, (Eq(f(x).diff(x), x),), (Eq(f(x), 0)))                                                               

In [21]: ft.evalf(subs={t:1})
Out[21]: 2.71828182845905
```

The idea would be that `dsolve` with initial conditions could return an `IVPSolution` object when it is unable to find an analytic solution to an initial value problem. Then the resulting object could be used with `subs`, `evalf` or `lambdify` for further work. With `lambidfy` it could use other numeric libraries like `scipy` to numerically integrate the ODEs. With `evalf` it could do a limited evaluation at a single value of `t`. When passed to `lambdify` or used with `evalf` this object should behave exactly as an analytic solution from `dsolve` would.

I think that this could make the bridge between SymPy and numeric code for working with ODEs more straight-forward. This idea is partly inspired by https://github.com/sympy/sympy/pull/17866#discussion_r344445364
