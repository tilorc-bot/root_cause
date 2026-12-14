# 25087: Polynomial square root (and n-th root in general)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25087](https://github.com/sympy/sympy/issues/25087) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2023-04-25 |
| **Updated** | 2023-04-27 |

## Body

I needed this recently and thought adding it to SymPy should be an easy win.

An easy implementation is to use `sqf_list`. If exponents of all factors are even and the constant term is a square, the square root of the polynomial is just the product of all factors raised to half of their exponents and the square root of the constant term. Otherwise the polynomial is not a square and we can return `None`. The algorithm for n-th root in general is analogous. Although `sqf_list` is not very efficient (it seems to first fully factorize into irreducible factors, then combine same-degree factors), that's the topic for another issue.

A more efficient algorithm is to see the polynomial as a formal power series, use Newton's method to find the square root of the FPS up to the x^(d/2) term, then see it as a polynomial and check if its square equals to the input. The time complexity will be the same as polynomial multiplication.

Of course. the square root is not unique. Some ground domains may not have a canonical choice of square root. Even if it does, there may not be an obvious an consistent way of translating it to the choice of polynomial square root, as in the case of GF(p). But at least for Z, Q, R the canonical choice is clear: let the leading coefficient be positive.
