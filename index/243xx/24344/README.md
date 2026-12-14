# 24344: equation of second order with complicated coefficients

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24344](https://github.com/sympy/sympy/issues/24344) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-12-04 |
| **Updated** | 2022-12-04 |

## Body

Hi, 
Imagine that you have an equation of second order in $r_3$ with some quite complicated coefficients that you have to solve:
$$\\frac{5 \\sqrt{3} r_{2} \\left(Z - 3\\right)}{Z - 2} + r_{3} + \\frac{r_{3}^{2} \\left(\\frac{\\sqrt{3} a_{0}}{8} + r_{2} \\cdot \\left(2 - Z\\right)\\right)}{a_{0} r_{2}} = 0$$

I tried to solve it directly with *sympy* but I obtained a very complicate result:
$$r_3 = \\frac{2 r_{2} \\left(- 2 a_{0} \\cdot \\left(8 Z^{2} r_{2} - \\sqrt{3} Z a_{0} - 32 Z r_{2} + 2 \\sqrt{3} a_{0} + 32 r_{2}\\right) + \\sqrt{2} \\sqrt{a_{0} \\cdot \\left(40 \\sqrt{3} Z^{3} r_{2} - 13 Z^{2} a_{0} - 280 \\sqrt{3} Z^{2} r_{2} + 67 Z a_{0} + 640 \\sqrt{3} Z r_{2} - 82 a_{0} - 480 \\sqrt{3} r_{2}\\right)} \\left(- 8 Z r_{2} + \\sqrt{3} a_{0} + 16 r_{2}\\right)\\right)}{\\left(- 8 Z r_{2} + \\sqrt{3} a_{0} + 16 r_{2}\\right) \\left(8 Z^{2} r_{2} - \\sqrt{3} Z a_{0} - 32 Z r_{2} + 2 \\sqrt{3} a_{0} + 32 r_{2}\\right)}$$

that the *symplify* function of *sympy* is not able to symplify.

However, if I make the substitution of the coefficients in $$r_3 = \\frac{- b - \\sqrt{- 4 a c + b^{2}}}{2 a}$$, i obtained:
$$r_3 = - \\frac{2 a_{0} r_{2} \\left(\\sqrt{2} \\sqrt{2 - \\frac{5 \\sqrt{3} \\left(Z - 3\\right) \\left(\\sqrt{3} a_{0} - 8 r_{2} \\left(Z - 2\\right)\\right)}{a_{0} \\left(Z - 2\\right)}} + 2\\right)}{\\sqrt{3} a_{0} - 8 r_{2} \\left(Z - 2\\right)}$$

that is nicer.

What should I do to get directly this result without having to make this substitution ?

Sincerely.

Pascal KREZEL

