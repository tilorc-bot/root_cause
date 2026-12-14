# 14804: Functions in rootisolation.py should assume rational bounds for intervals/rectangles

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14804](https://github.com/sympy/sympy/issues/14804) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-06-17 |
| **Updated** | 2019-02-09 |

## Body

Consider [L301](https://github.com/sympy/sympy/blob/eb6382a1cdd1a87f7ef950dc588923273d2afa0f/sympy/polys/rootisolation.py#L301): here K.zero/K.one are used to initialize boundaries for interval, isolating a real root.  Currently, K can be only ZZ, functions don't accept anything else, see e.g. [L503](https://github.com/sympy/sympy/blob/eb6382a1cdd1a87f7ef950dc588923273d2afa0f/sympy/polys/rootisolation.py#L503).  But it seems we can use same code for more generic situations, namely for polynomials over real algebraic fields (see PR diofant/diofant#630).  And that's important: only rational operations are made on boundaries of the root interval.  In short: if we start from rational boundaries - we will end with rational boundaries.

Does it make any sense to support generic (from the domain of coefficients for our polynomial) end points for the isolation interval?
