# 20941: Fails to Solve Definite Integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20941](https://github.com/sympy/sympy/issues/20941) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2021-02-11 |
| **Updated** | 2021-02-16 |

## Body

`integrate(u**2*sqrt(1-u**2),(u,0,1))`

This doesn't return a proper result in SymPy. It talks about a u>1 case, which we don't have, gives complicated expressions and doesn't plug in the limits.

Despite being SymPy syntax this exact same line works fine in WolframAlpha:
https://www.wolframalpha.com/input/?i=integrate%28u**2*sqrt%281-u**2%29%2C%28u%2C0%2C1%29%29
