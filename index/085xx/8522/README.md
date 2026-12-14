# 8522: manualintegrate is very slow on simple integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8522](https://github.com/sympy/sympy/issues/8522) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-11-26 |
| **Updated** | 2015-01-06 |

## Body

Integrals like e^(x^2)_x and e^(tan(x))_sec^2(x) are evaluated very fast.
However, integral e^(cos(x))_sin(x) is calculated very very slow.
Don't know why, but I have a feeling, that it enters some infinite loop.
Integral e^(cos(x))_cos(x) also doesn't finish calculations.

