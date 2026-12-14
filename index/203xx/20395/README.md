# 20395: Wrong order in `diophantine()` with `syms`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20395](https://github.com/sympy/sympy/issues/20395) |
| **State** | open |
| **Labels** | `solvers.diophantine` |
| **Opened** | 2020-11-08 |
| **Updated** | 2020-11-08 |

## Body

In [`diophantine.py`](https://github.com/sympy/sympy/blob/master/sympy/solvers/diophantine/diophantine.py) line 488--490
```python
dict_sym_index = dict(zip(syms, range(len(syms))))
return {tuple([t[dict_sym_index[i]] for i in var])
            for t in diophantine(eq, param, permute=permute)}
```
I think we should switch `syms` and `var` here. We want returns in the order of `syms` rather than `var`. Otherwise, it makes no sense to me. So it should be
```python
dict_var_index = dict(zip(var, range(len(var))))
return {tuple([t[dict_var_index[i]] for i in syms])
            for t in diophantine(eq, param, permute=permute)}
```
