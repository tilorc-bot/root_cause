# 22744: Printing x*conj(x) as mag(x)^2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22744](https://github.com/sympy/sympy/issues/22744) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-12-22 |
| **Updated** | 2022-01-03 |

## Body

Is there a way to simplify an expression such as x*conj(x) to mag(x)^2 automatically? Or when printing at least?


Also, is there a way to simplify x+conj(x) as 2*Re{x} and x-conj(x) as 2j*Im{x}?


Also, can Sympy identify the above with multiple variables? For example:
x*conj(y) + conj(x)*y = 2*Re{x*conj(y)} OR x*conj(y) - conj(x)*y = 2j*Im{x*conj(y)}


I'm thinking this is outside the scope of Sympy's simplification but thought I would ask regardless.


Bonus points if you can tell me how to print with "j" instead of the default "i".
