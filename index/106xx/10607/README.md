# 10607: Symbolic trigonometric simplifications need to be optimised

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10607](https://github.com/sympy/sympy/issues/10607) |
| **State** | open |
| **Labels** | `functions`, `simplify` |
| **Opened** | 2016-02-16 |
| **Updated** | 2019-03-20 |

## Body

Some trigonometric expressions can easily and quickly be simplified without ever calculating some of the functions in them just by using the known properties of the functions in the expression.

For example:

sin(2*pi)

is 0. So:

sin(pi*factorial(847937526693730893984732849857349))

is also 0. This does not require calculation of the factorial, but the property knowledge, that the result of the factorial is an even integer.

There are several other examples of expressions, like:

tan(pi*(1342^(87236487262873^(8732498237693269832+3)+5)-1))
,
is also 0. And others like:

cos(pi*(factorial(8629264243264^64862423642638763847)+1/2))

is 0.

etc.

Could this function properties parsing (especially trigonometric) be implemented in sympy? So many other trigonometric examples would be much faster to calculate. Some similar examples end up in an error or hours of calculation.

