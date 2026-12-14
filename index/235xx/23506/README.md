# 23506: `solveset` gets stuck trying to solve an inequality

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23506](https://github.com/sympy/sympy/issues/23506) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2022-05-16 |
| **Updated** | 2022-05-31 |

## Body

`solveset` gets stuck trying to solve an inequality. I waited 15 minutes before stopping the calculation.
The code I executed is this:

``` python
import sympy as sp

x = sp.symbols('x', real=True)
f = (-x**2/(abs(x)*(1 - x**2)) - 1/abs(x) + abs(x)/x**2)/sp.sqrt(1 - x**2)
sp.solveset(f > 0, domain=sp.Reals)
```

That seems to me particularly weird since applying the most obvious strategy to find the sign of  a `Mul`, that is studying the sign of its arguments:

``` python
Sp = sp.Reals
Sn = sp.EmptySet

for expr in f.args:
    S1 = sp.solveset(expr > 0, domain=sp.Reals)
    S2 = sp.solveset(expr < 0, domain=sp.Reals)
    S3 = (Sp.intersect(S1)).union(Sn.intersect(S2))
    S4 = (Sp.intersect(S2)).union(Sn.intersect(S1))
    Sp = S3
    Sn = S4

Sp
```

I got the solution within a second.

The version of sympy I'm using is 1.10.1.
