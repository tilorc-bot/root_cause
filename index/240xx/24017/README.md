# 24017: canonical way to know if you are dealing with SymPy object

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24017](https://github.com/sympy/sympy/issues/24017) |
| **State** | open |
| **Labels** | `core`, `matrices` |
| **Opened** | 2022-09-05 |
| **Updated** | 2022-09-23 |

## Body

I was surprised to (re)learn that Matrix does not derive from Basic. What is the most canonical way to know you are dealing with a SymPy object?
```python
>>> isinstance(eye(2), Basic)
False
```
I need such a definition for work in #23974 
