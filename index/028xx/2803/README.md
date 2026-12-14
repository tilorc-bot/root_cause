# 2803: Fourier transform of triangular function is not right

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2803](https://github.com/sympy/sympy/issues/2803) |
| **State** | open |
| **Labels** | `integrals`, `integrals.transforms` |
| **Opened** | 2014-01-19 |
| **Updated** | 2023-02-24 |

## Body

Both `fourier_transform(cos(t),t,omega)` and `fourier_transform(cos(t),t,omega)` return 0, which should be `DiracDelta` function. Check http://stackoverflow.com/questions/21202244/fourier-transform-in-sympy for detail.

