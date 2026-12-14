# 14371: apart, partial fraction expansion returns wrong result when expression contains repeated roots

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14371](https://github.com/sympy/sympy/issues/14371) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-03-02 |
| **Updated** | 2018-03-07 |

## Body

When using `apart(expression, full=True)`, if `expression` has repeated roots in the denominator, the result of the partial fraction expansion is not reliable. 

Examples:
`apart((z**2)/(z-0.9)**2, full=True)  returns 1`

`apart((z**2)/(z-1.2)**2, full=True) returns  1.0 + 3.5/(1.0*z - 1.2)`

` apart((z**2)/(z+2+1j)**2, full=True) returns PolynomialDivisionFailed: couldn't reduce degree in a polynomial division algorithm when dividing [EX(1), EX(0), EX(0)] by [EX(-0.0016*(-7.0 + 24.0*I)*(7.0 + 24.0*I))]`

I haven't been able to fully grasp the algorithm (in annex), to understand what is happening yet.
[p157-bronstein.pdf](https://github.com/sympy/sympy/files/1776968/p157-bronstein.pdf)

