# 27592: sign error when integrating the derivative of DiracDelta

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27592](https://github.com/sympy/sympy/issues/27592) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2025-02-14 |
| **Updated** | 2025-02-15 |

## Body

The following command:

r=Symbol('r', real = True)
integrate(r*(DiracDelta(r).diff(r)).subs(r, 1-r), (r, 0, 2), meijerg = False)

returns -1 while it should return 1. However, when we force the simplification of the integrand before calling integrate:

integrate(simplify(r*(DiracDelta(r).diff(r)).subs(r, 1-r)), (r, 0, 2), meijerg = False)

we get the correct result.
