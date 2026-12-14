# 9494: integral of tangent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9494](https://github.com/sympy/sympy/issues/9494) |
| **State** | open |
| **Labels** | `integrals`, `simplify` |
| **Opened** | 2015-06-09 |
| **Updated** | 2022-10-06 |

## Body

Try integrate tan(x) and sympy gives the nonsensical answer 
integrate(tan(x), x) produces

-1/2*log(sin(x)^2 -1)

Right off the bat sin(x)^2 - 1 is non positive and taking log makes no sense in the reals.

Sympy apparently wants to produce -1/2*log(1 - sin(x)^2) which is just log(|sec(x)|)

