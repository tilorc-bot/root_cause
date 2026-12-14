# 9691: allow set of timeout when solving expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9691](https://github.com/sympy/sympy/issues/9691) |
| **State** | open |
| **Labels** | `Needs Decision`, `Uncategorised` |
| **Opened** | 2015-07-18 |
| **Updated** | 2024-04-04 |

## Body

I'm currently developing a plugin to allow sympy support inside searx: asciimoo/searx#384.

The Problem is that this is a web application, and queries like `solve(Eq(cos(x)^2+sin(2*x+pi),tan(1)),x)` are able to DDOS searx instances. To solve this we need a clear way to set a a timeout for calculations.

For example, SymPy Gamma has the same issue: http://gamma.sympy.org/input/?i=solve%28Eq%28-sin%282*x%29+%2B+cos%28x%29**2%2Ctan%281%29%29%2C+x%29

