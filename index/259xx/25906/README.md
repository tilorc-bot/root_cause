# 25906: inconsistent `measure` of `simplify` 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25906](https://github.com/sympy/sympy/issues/25906) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2023-11-16 |
| **Updated** | 2025-03-11 |

## Body

The `measure` argument in `simplify` allows for custom complexity measure function. However, it is not consistently propagated through all inner functions. For instance, consider the [the `_futrig` in `trigsimp.py`](https://github.com/sympy/sympy/blob/67e4a5c07c390d648601e8fbd6937c877c7438bb/sympy/simplify/trigsimp.py#L1186):

```python
    Lops = lambda x: (L(x), x.count_ops(), _nodes(x), len(x.args), x.is_Add)
    trigs = lambda x: x.has(TrigonometricFunction)
```

It always utilizes the default `count_ops`, regardless of any custom measure specified in the `simplify` function.
