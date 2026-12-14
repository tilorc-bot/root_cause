# 4300: "better" tan(x**2).diff(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4300](https://github.com/sympy/sympy/issues/4300) |
| **State** | open |
| **Labels** | `calculus`, `functions`, `imported`, `integrals` |
| **Opened** | 2008-11-18 |
| **Updated** | 2022-09-21 |

## Body

bc.. Failed example:
    tan(x**2).diff(x)
Expected:
    2_x_cos(x**2)**(-2)
Got:
    2_x_(1 + tan(x**2)**2)

[20:11] <ondrej> well, tan(x).diff(x)
[20:11] <ondrej>             return S.One + self**2
[20:11] <ondrej> so the fix is trivial in tan.fdiff

p. Original issue for "#4300":https://github.com/sympy/sympy/issues/4300: "http://code.google.com/p/sympy/issues/detail?id=1201":http://code.google.com/p/sympy/issues/detail?id=1201

p. Original author: "https://code.google.com/u/Vinzent.Steinberg@gmail.com/":https://code.google.com/u/Vinzent.Steinberg@gmail.com/

