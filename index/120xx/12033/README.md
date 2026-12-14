# 12033: Deadly slow algorithm of integrate() for "x^n * cos(x)" type of integrals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12033](https://github.com/sympy/sympy/issues/12033) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-01-09 |
| **Updated** | 2017-01-12 |

## Body

The calculation of the following integral did not converge after several minutes: 
integrate( x**10 * cos(x) )

Whereas the equivalent integral written in complex formalism succeed:
x = Symbol("x", real=True)
( integrate( x**10 * (exp(I*x)+exp(-I*x))/2 ) ).expand(complex=True)

The similar issue holds for sin(x).
