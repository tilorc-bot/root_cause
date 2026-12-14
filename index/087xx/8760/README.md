# 8760: Proposition: assumptions for functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8760](https://github.com/sympy/sympy/issues/8760) |
| **State** | open |
| **Labels** | `Enhancement`, `assumptions` |
| **Opened** | 2015-01-07 |
| **Updated** | 2015-03-17 |

## Body

Continuing my line of thought from #8205, #8759, and with relation to the discussion at #2671, I propose here a list of "assumptions" of functions, that can be incorporated into the (old) assumption mechanism, or lie next to it.

```
additive
    preserves the addition operation
algebraic
    a function that can be defined as the root of a polynomial equation
analytic
    can be defined locally by a convergent power series
arithmetic
    a function from the positive integers into the complex numbers
bijective
    ...
bounded
    the set of its values is bounded
concave
    ...
constant
    a function whose (output) value is the same for every input value
continuous
    ...
convex
    ...
decreasing
    ...
differentiable
    a function whose derivative exists at each point in its domain
entire
    ...
even
    is symmetric with respect to the Y-axis
exponential
    ...
holomorphic
    ...
homeomorphism
    ...
hyperbolic
    ...
identity
    ...
increasing
    ...
indicator
    a function defined on a set X that indicates membership of an element in a subset A of X, having the value 1 for all elements of A and the value 0 for all elements of X not in A
injective
    a function that preserves distinctness: it never maps distinct elements of its domain to the same element of its codomain
integrable
    ...
linear
    a polynomial function of degree zero or one, or is the zero polynomial
logarithmic
    ...
meromorphic
    ...
monotone
    ...
multiplicative
    preserves the multiplication operation
nowhere_continuous
    ...
odd
    is symmetric with respect to the origin
periodic
    a function that repeats its values in regular intervals or periods
polynomial
    an expression consisting of variables (or indeterminates) and coefficients, that involves only the operations of addition, subtraction, multiplication, and non-negative integer exponents
quadratic
    a polynomial of degree 2
rational
    a function which can be defined by a rational fraction such that both the numerator and the denominator are polynomials
smooth
    has derivatives of all orders
step
    that can be written as a finite linear combination of indicator functions of intervals
strictly_concave
    ...
strictly_convex
    ...
strictly_decreasing
    ...
strictly_increasing
    ...
strictly_monotone
    ...
subadditive
    for which the value of f(x+y) is less than or equal to f(x)+f(y)
superadditive
    for which the value of f(x+y) is greater than or equal to f(x)+f(y)
surjective
    ...
transcendental
    a function that is not algebraic
trigonometric
    ...
unbounded
    ...
```

Then, just like in `core/assumptions.py`, `FactRules` can be defined and applied. What do you think?

