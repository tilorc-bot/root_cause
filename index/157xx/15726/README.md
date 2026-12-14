# 15726: Symbolic integral for sum of functions fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15726](https://github.com/sympy/sympy/issues/15726) |
| **State** | open |
| **Labels** | `integrals.manualintegrate`, `integrals.risch` |
| **Opened** | 2019-01-03 |
| **Updated** | 2019-03-12 |

## Body

I am trying to obtain the indefinite integrate of a function _f_ that is a linear combination of three other functions (_f1_, _f2_, _f3_). I am using version SymPy version 1.3 in python 2.7:

`import sympy as sp`
`a1, V, b, a2, a3 = sp.symbols('a1 V b a2 a3', nonzero = True)`
`f1 = a1/(V-b)`
`f2 = - a2/(V**2 + 2*b*V - b**2)`
`f3 = - a3/V`
`f = f1 + f2 + f3`

If I integrate _f1_, _f2_ and _f3_ separately, the integrate() function returns the right answer for each function. If I try to integrate f, I get three answers:

1) `sp.integrate(f, V)` halts and never returns an answer
2) `sp.integrate(f, V, risch=True)` halts and never returns an answer
3) `sp.integrate(f, V, manual=True)` Returns:
`a1*log(V - b) + a2*Integral(1/(-V**2 - 2*V*b + b**2), V) - a3*log(V)`

Is there a way to get the right answer for function _f_ without having to manually integrate the other functions? I am using

Thanks
