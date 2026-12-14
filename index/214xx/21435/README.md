# 21435: `Normal.free_symbols` vs `Indexed.free_symbols`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21435](https://github.com/sympy/sympy/issues/21435) |
| **State** | open |
| **Labels** | `core`, `stats` |
| **Opened** | 2021-05-05 |
| **Updated** | 2021-05-19 |

## Body

This is related to #14899. Compare `Normal` and `Indexed` response to free symbols queries:

```python
>>> from sympy.stats import Normal
>>> X = Normal('X', 2, 4)
>>> [(i,type(i)) for i in X.free_symbols]
[(X, <class 'sympy.stats.rv.RandomSymbol'>)]
>>> [(i,type(i)) for i in X.expr_free_symbols]
[(X, <class 'sympy.core.symbol.Symbol'>)]

vs

>>> Fx = IndexedBase("F")[x]
>>> [(i,type(i)) for i in Fx.expr_free_symbols]
[(F[x], <class 'sympy.tensor.indexed.Indexed'>)]
>>> [(i,type(i)) for i in Fx.free_symbols]
[(F[x], <class 'sympy.tensor.indexed.Indexed'>), (x, <class 'sympy.core.symbol.Symbol'>), (F, <class 'sympy.core.symbol.Symbol'>)]
```

It seems like `Normal` should give this:
```python
>> [(i,type(i)) for i in X.expr_free_symbols]
[(X, <class 'sympy.stats.rv.RandomSymbol'>)]
>> [(i,type(i)) for i in X.free_symbols]
[(X, <class 'sympy.stats.rv.RandomSymbol'>), (X, <class 'sympy.core.symbol.Symbol'>)]

