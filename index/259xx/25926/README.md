# 25926: Unable to simplify simple {cosh, sinh, exp} expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25926](https://github.com/sympy/sympy/issues/25926) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2023-11-26 |
| **Updated** | 2023-11-26 |

## Body

Pfuuu... everytime I try Sympy, it is the contrary of helpful...
```
r = (cosh(x) - 1) / (cosh(x) + sinh(x))
s = (1 - exp(-x))**2 /2
simplify(r-s)
```
Sorry, but it should return `0` and not `-((exp(x) - 1)**2*exp(x) - 2*(cosh(x) - 1)*exp(2*x))*exp(-3*x)/2`
