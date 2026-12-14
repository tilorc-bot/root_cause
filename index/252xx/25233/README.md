# 25233: erfinv is not valid on 1.0 - smaller_than_epsilon

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25233](https://github.com/sympy/sympy/issues/25233) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2023-06-12 |
| **Updated** | 2023-06-15 |

## Body

On sympy 1.12.

`sympy.erfinv` is not valid on expression `1 - small`. I would expect it to return the same as a `erfcinv(small)` call.
It needs some extra care to make it work.

It looks like it's related to the default float behaviour where float loose information too early on some case. But even if I force the information to be retained using explicit Add, Mul and evaluate=False, the result can still be invalid with bare evalf call.

```python
p_error = 6.3342483999973e-21
# stays symbolic, see sympy issues/24684
print(sympy.erfcinv(p_error).evalf())

# is invalid, oo
print( sympy.erfinv(sympy.sympify(1)-p_error) )

# is invalid, oo
print( sympy.erfinv(sympy.sympify('1 - {p_error}')) )

# work
print(sympy.erfinv(sympy.Float(1, 40)-p_error))

# is invalid, oo, at least in this case erfinv could use erfcinv or have the precision right.
print(sympy.erfinv(sympy.Add(1, sympy.Mul(sympy.Integer(-1), 6.3342483999973e-21), evaluate=False).evalf()))

# work
print(sympy.erfinv(sympy.Add(1, sympy.Mul(sympy.Integer(-1), 6.3342483999973e-21), evaluate=False).evalf(32)))

# ref result
print(scipy.special.erfcinv(p_error))                                       # ref result
```
prints

```python
erfcinv(6.3342483999973e-21)
oo
oo
6.63569423001315
oo
6.6356942300131553010290374432573
6.635694230013153
```


