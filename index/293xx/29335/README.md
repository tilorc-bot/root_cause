# 29335: Concrete and symbolic versions don't match with negative roots

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29335](https://github.com/sympy/sympy/issues/29335) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2026-03-05 |
| **Updated** | 2026-03-07 |

## Body

Consider this concrete example:
```py
>>> import sympy as sp
>>> expr1 = sp.S(-8)**sp.Rational(1, 3)
>>> sp.ask(sp.Q.real(expr1))
False
```
If I make a symbolic equivalent:
```py
>>> n = sp.Symbol('n', negative=True)
>>> q = sp.Symbol('q', rational=True, integer=False)
>>> sp.ask(sp.Q.real(n**q))
None
```

See https://github.com/sympy/sympy/issues/26545, it mentions a similar gap in `_eval_is_extended_real` for non-real bases.
