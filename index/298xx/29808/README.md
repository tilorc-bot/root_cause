# 29808: Collect function applies order inconsistently

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29808](https://github.com/sympy/sympy/issues/29808) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-05-28 |
| **Updated** | 2026-05-29 |

## Body

The `collect(expr, syms)` function is supposed to prioritize earlier entries in `syms`, but this fails in certain cases:
```
>>> import sympy as sp
>>> from sympy.abc import x,y
>>> sp.collect(y*x**3 + sp.pi*y*x**3, [y*x**3, y*x**2])
x**2*y*(x + pi*x)
```
I would expect a result of
```
x**3*y*(1 + pi)
```
which is the result I get if I omit the second entry in `syms`.
Inspecting the source code, I suspect the issue is in line 183 of `sympy/simplify/radsimp.py`, which handles the case where the symbols to be collected are compound expressions:
```
rv = collect(expr.subs(reps)...
```
Here, all the instances non-simple entries in `syms` are replaced by dummy symbols stored in the dictionary `reps`, but passing a dictionary removes information about the order of `syms`. If this instead used the version of `expr.subs` which takes an ordered list of key-value pairs, I believe that would fix the issue
