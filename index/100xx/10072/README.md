# 10072: Unable to integrate sin(exp(x)) and 2*sin(x^2)/x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10072](https://github.com/sympy/sympy/issues/10072) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-10-29 |
| **Updated** | 2015-10-29 |

## Body

SymPy seems to be unable to integrate `sin(exp(x))` and `2*sin(x^2)/x` (tested with Live Shell).

This is kind of surprising, since both integrals are easily solved by substituting `u=exp(x)` (first case) or `u=x^2` (second case), resulting in the new integral `sin(u)/u`, which SymPy knows to be `Si(u)`.

Why doesn't it consider these substitutions?

