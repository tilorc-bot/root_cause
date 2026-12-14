# 29576: Limit of x*(sin(x + 1/x) - sin(x)) incorrectly diverges instead of remaining bounded

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29576](https://github.com/sympy/sympy/issues/29576) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-03-28 |
| **Updated** | 2026-03-28 |

## Body

## Description

SymPy appears to give an incorrect result when evaluating the limit of a scaled oscillatory difference.

For example:
'''
from sympy import Symbol, oo, sin, limit

x = Symbol(‘x’, real=True)

expr = x * (sin(x + 1/x) - sin(x))
print(limit(expr, x, oo))

'''

## Observed behavior

oo * sign(AccumBounds(-2, 2))


## Expected behavior

Using the small-angle approximation:

sin(x + 1/x) - sin(x) ≈ (1/x)*cos(x)

Multiplying by x:

x * (sin(x + 1/x) - sin(x)) ≈ cos(x)

Since cos(x) oscillates between -1 and 1, the expression remains bounded. So the expected result is:

AccumBounds(-1, 1)


## Possible cause

This behavior appears to result from the inner expression being evaluated using AccumBounds independently, losing the correlation between sin(x + 1/x) and sin(x).

When this uncorrelated bound is then multiplied by x, the lack of structural dependency tracking leads to an incorrect unbounded result.


## Possible direction

This may require improving how AccumBounds interact with scaling operations, or preserving the structure of oscillatory expressions before applying bounding rules.

One possible direction is to avoid treating the inner difference as independent bounds and instead preserve symbolic correlation between terms before applying limit heuristics.

