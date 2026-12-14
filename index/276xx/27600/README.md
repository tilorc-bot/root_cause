# 27600: DeltaDirac(oo) sometimes appears when integrating derivative of DeltaDirac and cannot be simplified to zero

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27600](https://github.com/sympy/sympy/issues/27600) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2025-02-15 |
| **Updated** | 2025-03-02 |

## Body

The result of the following command

r = Symbol('r', real = True)
integrate(DiracDelta(r-1, 1), (r, 0, oo))

is DiracDelta(oo) which is technically correct but we would prefer 0 as produced by the similar command:

integrate(DiracDelta(r, 1), (r, -1, oo))

It is inconvenient also because simplify(DiracDelta(oo)) does not produce 0, so we have to remove DiracDelta(oo) by hand for example with the subs method.
