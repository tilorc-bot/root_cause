# 25583: ambiguity in SingularityFunction.rewrite(Heaviside)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25583](https://github.com/sympy/sympy/issues/25583) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2023-08-23 |
| **Updated** | 2023-08-24 |

## Body

In the `SingularityFunction(x,a,n).rewrite(Heaviside)` for n in (-1,-2), there is not a test for whether or not the `x` is univariate or not: an arbitrary symbol of `x`'s free symbols is selected as the variable of differentiation. There could also be free symbols in `a`. 

```python
        if n == -2:
            return diff(Heaviside(x - a), x.free_symbols.pop(), 2)
        if n == -1:
            return diff(Heaviside(x - a), x.free_symbols.pop(), 1)
```

So there might be more than one answer returned in something like:
```python
>>> SingularityFunction(b + 2*c, a, -2).rewrite(Heaviside)
(1 or 4)*DiracDelta(d + 2*c - a, 1) # depends on whether the `b` or `c` is selected
```
