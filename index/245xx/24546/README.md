# 24546: dsolve() hangs when using hint="all_Integral"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24546](https://github.com/sympy/sympy/issues/24546) |
| **State** | open |
| **Labels** | `Performance`, `integrals`, `integrals.meijerg`, `solvers.dsolve` |
| **Opened** | 2023-01-18 |
| **Updated** | 2023-01-19 |

## Body

When solving differential equations with Heaviside functions, a meijerg function appears in the outcome. This should be preventable when using the hint `all_Integral`. However, `dsolve()` hangs on the differential equation, it gets stuck in the `solve()` call in the nth algebraic matcher. This should not be the case.

```
import sympy as sp
w = sp.symbols('w', cls=sp.Function)
x = sp.symbols('x')
C1, C2, C3, C4 = sp.symbols('C1 C2 C3 C4')
Q, a, b, EI = sp.symbols('Q, a, b, EI')
q = Q*(1 - sp.Heaviside(x-a))+F*sp.DiracDelta(x-(a+b))
diffeq = sp.Eq(EI*sp.diff(w(x),x,4),q)
w = sp.dsolve(diffeq,hint="all_Integral")
w = w.rhs
print(w)
```

Prior discussion in [google groups](https://groups.google.com/g/sympy/c/olLV1La7bKs)
