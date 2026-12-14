# 25532: ask: Fails to raise inconsistent assumptions exception when Q.positive([a matrix]) is an assumption

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25532](https://github.com/sympy/sympy/issues/25532) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2023-08-17 |
| **Updated** | 2026-02-14 |

## Body

```python
from sympy.abc import a
from sympy import ask, Q, MatrixSymbol
X = MatrixSymbol('X', 2, 2)

ask(Q.positive(X)) # returns False as expected as it doesn't make sense for a matrix to be positive

ask(Q.is_true(a),  (Q.is_true(a) & Q.positive(X))) # True instead of raising inconsistent assumptions exception 

ask((Q.positive(X) | Q.positive(a)) & ~Q.positive(a), Q.positive(X) & ~Q.positive(a)) # True instead of False
```

What's happening here is that satask doesn't think that Q.positive(X) is False but `key(*args)._eval_ask(assumptions)` does. 
