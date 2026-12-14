# 22372: solveset's linear_eq_to_matrix does not support RandomSymbol instance

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22372](https://github.com/sympy/sympy/issues/22372) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2021-10-26 |
| **Updated** | 2021-10-30 |

## Body

The reason is that there has a check instance function in `linear_eq_to_matrix `:
```python
    for i in symbols:
        if not isinstance(i, Symbol):
            raise ValueError(filldedent('''
            Expecting a Symbol but got %s
            ''' % i))
```
However, it actually does support the RandomSymbol, and simply change this code to:
```python
    for i in symbols:
        if not (isinstance(i, Symbol) or isinstance(i,sympy.stats.rv.RandomSymbol)):
            raise ValueError(filldedent('''
            Expecting a Symbol but got %s
            ''' % i))
```
will work.
