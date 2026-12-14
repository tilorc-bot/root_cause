# 14714: ENH: lambdify via Numba

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14714](https://github.com/sympy/sympy/issues/14714) |
| **State** | open |
| **Labels** | `codegen`, `utilities.lambdify` |
| **Opened** | 2018-05-13 |
| **Updated** | 2025-09-03 |

## Body

I had a really big SymPy expression which I lambdified using the 'numpy' option. The resulting function was called by an ode solver. As the function was very slow, I was looking for alternatives; finally, I implemented my own translation to Numba and the result is very very fast if compared to `numpy`.

I prepared a simple package:
https://github.com/jankoslavic/numbafy

Would it be possible to implement something similar to SymPy directly?

For speed comparison see:
https://twitter.com/jankoslavic/status/995748211313774592

