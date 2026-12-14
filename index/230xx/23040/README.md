# 23040: Should Float(1.0)*Symbol(x) simplify?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23040](https://github.com/sympy/sympy/issues/23040) |
| **State** | open |
| **Labels** | `floats`, `simplify` |
| **Opened** | 2022-02-08 |
| **Updated** | 2022-02-17 |

## Body

I'm wondering what you feel regarding our current behavior:
```python
>>> (Float(1.0)*x).simplify()
1.0⋅x
```
Since 1.0 is exactly representable in all floating point systems that I know of, I would argue that `.simplify()` should return `x` here. Especially since we have:
```python
>>> Float(1.0) == 1
True
```
