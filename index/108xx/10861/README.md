# 10861: dioph_linear doesn't use param

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10861](https://github.com/sympy/sympy/issues/10861) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2016-03-18 |
| **Updated** | 2019-07-14 |

## Body

The docstring of `diop_linear` is slightly misleading in that it says that `param` will be used if provided. Actually, the name of `param` is used as the base name for the resulting equations:

```
>>> diop_solve(2*x+3*y+5, z)
(3*z_0 + 5, -2*z_0 - 5)
```

In addition, the attributes of `param` are ignored and the resulting symbol in the result will simply have the `integer` assumption.

Perhaps if the result contains only one free symbol then `param` could be used _unmodified_ else subsequent substitution results are complicated, e.g. replacing the symbol in the result with 1 looks like this:

``` python
>>> diop_solve(2*x+3*y+5, z)
(3*z_0 + 5, -2*z_0 - 5)
>>> _[0].subs(_[0].free_symbols.pop(), 1)
8
```

instead of

``` python
>> diop_solve(2*x+3*y+5, z)
(3*z + 5, -2*z - 5)
>> _[0].subs(z, 1)
8
```

