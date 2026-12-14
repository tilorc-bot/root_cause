# 9101: integrate(log(x+sqrt(x**2+y**2+z**2)), z) failed. Mathematica calculates this integral. How can I calculate it by SymPy?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9101](https://github.com/sympy/sympy/issues/9101) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-03-06 |
| **Updated** | 2019-06-20 |

## Body

Below I put the results given by Mathematica
-y + Z ArcTan[y/Z] - Z ArcTan[(x y)/(Z Sqrt[x^2 + y^2 + Z^2])] + 
 y Log[x + Sqrt[x^2 + y^2 + Z^2]] + x Log[y + Sqrt[x^2 + y^2 + Z^2]]

