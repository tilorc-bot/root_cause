# 29567: Limit of sin(x + 1/x) - sin(x) incorrectly returns AccumBounds(-2, 2)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29567](https://github.com/sympy/sympy/issues/29567) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2026-03-27 |
| **Updated** | 2026-04-26 |

## Body

I checked existing issues (for example, #28313), but I couldn’t find anything that specifically covers this kind of behavior where correlation between oscillatory terms is lost during limit evaluation.

## Description

SymPy appears to give an incorrect result when evaluating limits of expressions involving closely related oscillatory terms, where the arguments differ by a quantity that tends to zero.

For example:

from sympy import Symbol, oo, sin, limit

x=Symbol('x', real=True)

expr = sin(x + 1/x) - sin(x)
print(limit(expr, x, oo))

## Observed behavior

AccumBounds(-2, 2)

## Expected behavior

Using the small-angle approximation:

sin(x + h) - sin(x) ≈ h*cos(x) for small h

Letting h = 1/x, we get:

sin(x + 1/x) - sin(x) ≈ (1/x)*cos(x) -> 0 as x ->oo

So the expected result is:

0

## Possible cause

From the observed behavior, it appears that SymPy evaluates sin(x + 1/x) and sin(x) independently as AccumBounds(-1, 1), and then subtracts them, resulting in AccumBounds(-2, 2).

This loses the correlation between the two expressions even though their arguments differ by a quantity that tends to zero as x -> oo.

## Possible direction

This might be improved by transforming the expression prior to limit evaluation in a way that preserves the relationship between the terms. For example:
	- Using the identity:
sin(a) - sin(b) = 2*sin((a - b)/2)*cos((a + b)/2)
	- Or applying a series expansion in terms of 1/x as x ->oo

These approaches may allow the limit to be evaluated more accurately by making the small difference between the arguments explicit.

I’d be happy to explore this further if this is considered a useful direction

