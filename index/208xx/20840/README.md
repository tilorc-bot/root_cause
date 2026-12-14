# 20840: Polynomial utilities for decomposing sign

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20840](https://github.com/sympy/sympy/issues/20840) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-01-21 |
| **Updated** | 2021-01-21 |

## Body

Often, it's more beautiful to work on polynomials like `-(x**2 + x + 1)` than `-x**2 - x - 1` such that the sign and the polynomial are manipulated separately.

I don't think that `LC` or `as_content_primitive` is sufficient for this. Does the polynomial framework have specific features like `sign` or `as_sign_primitive` or whatever it is called to extract the sign of the leading coefficient? 

Using `sympy.sign` would only work for univariate polynomials with integer or rational coefficients, and I don't think that it's applicable if the coefficients are symbolic (like polynomial itself) because it returns symbolic sign.

Although there may or may not be some ambiguity to define the leading sign, especially for treating multivariate polynomials or dealing with domains like algebraic field, I would find out a way of defining sign consistently for them.
