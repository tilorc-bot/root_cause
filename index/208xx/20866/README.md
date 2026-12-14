# 20866: Not a precise computation involving cos() and acos()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20866](https://github.com/sympy/sympy/issues/20866) |
| **State** | open |
| **Labels** | `Could Close`, `floats` |
| **Opened** | 2021-01-27 |
| **Updated** | 2021-02-02 |

## Body

Dear friends.
Playing around with Euler angles I obtained the angle theta = -acos(sqrt(Rational(5/6))). Then I wanted to compute precisely both cos(theta) and sin(theta). However, when I type  cos(theta), I obtain the weird 
`sqrt(15011998757901654)/134217728`
So I thought that it was not simplifying. However simplification gives the same and  I have not find the way of obtaining the trivial 
`sqrt(5/6)`
What is the problem? Squaring? the implementation of acos or cos? Sympy should be clever enough to know the simmetry of cos() and to evaluate cos(acos(x))  as x for every expresion x, shouldn't it? 
Thank you in advance for your time and help.
Singladur
