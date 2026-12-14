# 19163: Checking the equality of two inequalities gives an erroneous result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19163](https://github.com/sympy/sympy/issues/19163) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-04-21 |
| **Updated** | 2020-04-23 |

## Body

The code:

```python
a, b = sp.symbols('a, b', real=True, positive=True)
((-a+b) > 0) == ((a-b) < 0)
```

Gives a `False` result, tough both inequalities have the same result, so it should be `True`.
