# 20339: `replacement` not working when replacing sympy.Functions by derived sympy.Functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20339](https://github.com/sympy/sympy/issues/20339) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-10-25 |
| **Updated** | 2020-11-01 |

## Body

I want to define a custom `Pow` Function based on `sympy.Pow`:
```
import sympy as sp
class CustomPow(sp.Pow):
    def __repr__(self):
        return 'CustomPow'
```

Unfortunately I cannot replace `sp.Pow` by `CustomPow` in nested exrpessions :

- `sp.sympify('x**y').replace(sp.Pow, CustomPow)` works and yields `CustomPow`
- `sp.sympify('a + 3/(x**y)').replace(sp.Pow,CustomPow)` does not work and yields `a + 3*x**(-y)`

In contrast, replacing `sp.Pow` by `sp.Mul` works in both situations:

- `sp.sympify('x**y').replace(sp.Pow, sp.Mul)` works and yields `x*y`
- `sp.sympify('a + 3/(x**y)').replace(sp.Pow,sp.Mul)` works and yields `a - 3*x*y`



