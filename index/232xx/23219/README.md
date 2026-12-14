# 23219: Improve simplify documentation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23219](https://github.com/sympy/sympy/issues/23219) |
| **State** | open |
| **Labels** | `Documentation`, `simplify` |
| **Opened** | 2022-03-08 |
| **Updated** | 2026-03-26 |

## Body

In https://github.com/Mathics3/mathics-core/issues/154#issuecomment-1060464149 the usage of SymPy is discussed and the following was suggested as a way to improve the documentation of simplify:

"
In the docs somewhere I think it would be useful to list the kinds of heuristics used e.g.

Feature looked for in simplification (roughly in this order):

    expression contains a KroneckerDelta
    expression contains a BesselBase
    expression contains a TrigonometricFunction or HyperbolicFunction
    expression contains a log
    expression contains a CombinatorialFunction, or gamma
    expression contains a Sum
    expression contains an Integral
    expression contains a Product
    expression contains a Quantity
"

Although one can describe this with more or less detail, some sort of high-level description along these lines can be useful. For example to understand why a Sum evaluated to a log may not simplify further the first time simplify is executed.
