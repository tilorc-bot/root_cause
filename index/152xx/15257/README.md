# 15257: ode.constantsimp should simplify implicit equations for f(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15257](https://github.com/sympy/sympy/issues/15257) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.constantsimp` |
| **Opened** | 2018-09-17 |
| **Updated** | 2020-03-06 |

## Body

```julia
In [1]: from sympy.solvers.ode import constantsimp

In [2]: C1 = Symbol('C1')

In [3]: constantsimp(Eq(f(x) + cos(f(x)), C1), [C1])
Out[3]: f(x) + cos(f(x)) = C₁
```

I think that `constantsimp` could be taught to spot that this is an implicit equation for `f(x)` in terms of `C₁` and can be rearranged to `f(x) = C₁`.

This arises in
```julia
In [4]: dsolve( (1 - sin(f(x))) * f(x).diff(x), f(x), hint='separable')
Out[4]: f(x) + cos(f(x)) = C₁
```
