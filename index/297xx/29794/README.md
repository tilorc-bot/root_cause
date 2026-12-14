# 29794: A negative summation is somehow simplified to a piecewise that retains the sum's index even though there are no more summations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29794](https://github.com/sympy/sympy/issues/29794) |
| **State** | open |
| **Labels** | `concrete`, `functions.elementary.piecewise`, `simplify` |
| **Opened** | 2026-05-26 |
| **Updated** | 2026-05-31 |

## Body

Take the following summation.  It should simplify to a simple number; instead the negative of the sum simplifies to a piecewise that somehow still has the sum's index:

```python
i=symbols('i',integer=True)
s=Sum(Piecewise((i**2, i >= S(174)/25), (0, True)), (i, 0, 12))
# Print the summation
pprint(s)
# Doesn't simplify
pprint(s.simplify())
# Simplifies to the wrong result: a Piecewise that somehow still has the sum's index
pprint((-s).simplify())
# Recognizes correctly that the result is a single number
pprint(s.n())
# Same
pprint((-s).n())
```

