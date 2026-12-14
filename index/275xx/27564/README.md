# 27564: sympy.frac, sympy.floor, and sympy.ceiling can't be simplified properly under certain conditions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27564](https://github.com/sympy/sympy/issues/27564) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-02-07 |
| **Updated** | 2025-02-12 |

## Body

```
x = sympy.Symbol("x", real=True)
print(sympy.simplify(sympy.frac(x) >= 0))
print(sympy.simplify(sympy.frac(x) <= 1))
```

yields `True` and `True` so presumably `1 - sympy.frac(x)` should be behave the same way, but it doesn't.

```
x = sympy.Symbol("x", real=True)
print(sympy.simplify(1 - sympy.frac(x) >= 0))
print(sympy.simplify(1 - sympy.frac(x) <= 0))
```

yields

```
frac(x) - 1 <= 0
frac(x) - 1 >= 0
```
