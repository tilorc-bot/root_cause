# 29751: SymPy branch-cut related defect in definite integration of a Beta-type integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29751](https://github.com/sympy/sympy/issues/29751) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite`, `integrals.meijerg` |
| **Opened** | 2026-05-06 |
| **Updated** | 2026-11-13 |

## Body

SymPy branch-cut related defect in definite integration of a Beta-type integral:
```
sp.integrate(x**sp.Rational(1, 3) * (1 - x)**sp.Rational(1, 2), (x, 0, 1))
```
SymPy gives:
```
-2*hyper((-1/3, 3/2), (5/2,), 1)/3
```
which is numerically negative, even though the integrand is nonnegative on [0,1]. The correct value is:
```
sp.beta(sp.Rational(4, 3), sp.Rational(3, 2))
```

For reference, Mathematica gives 
```
(-36*Sqrt[Pi]*Gamma[1/3])/(55*Gamma[-1/6])
```
which is equivalent to the beta result.
