# 27826: `ask` queries involving relational predicate are very slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27826](https://github.com/sympy/sympy/issues/27826) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-03-25 |
| **Updated** | 2025-03-31 |

## Body

```python
>>> from sympy.abc import x, y
>>> from sympy import ask, Q
>>> from timeit import timeit
>>> 
>>> timeit(lambda : ask(Q.eq(x, 1) | Q.eq(y, -1), Q.integer(x) & Q.integer(y)), number=1)
1.4835662909999998
>>> timeit(lambda : ask(Q.eq(x, 1), Q.integer(x) & Q.integer(y)), number=1)
0.7625802500000063
>>> timeit(lambda : ask(Q.eq(x, 1) | Q.eq(y, -1)), number=1)
0.01366737499999715
```

The slowness seems to be caused by the recursive handlers. If I comment out the following:
```python
# direct resolution method, no logic
res = key(*args)._eval_ask(assumptions)
if res is not None:
    return bool(res)
```
then the the times are much better:
```python
>>> timeit(lambda : ask(Q.eq(x, 1) | Q.eq(y, -1), Q.integer(x) & Q.integer(y)), number=1)
0.0454561249999994
```

Edit: I believe I tried commenting out lra_satask and that had no effect on speed. So I don't think the issue is that lra_satask is slow and multiple calls to it from the recursive handlers are multiplying that slowness. But I could be wrong.
