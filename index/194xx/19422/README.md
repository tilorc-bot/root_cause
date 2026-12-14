# 19422: subs doesn't like Mul with Float

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19422](https://github.com/sympy/sympy/issues/19422) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-05-24 |
| **Updated** | 2020-05-27 |

## Body

```python
>>> (-1.*y*z).subs(-1., x)
x*y*z
>>> (2*y*z).subs(2*y,x)
x*z
>>> (-1.*x*y).subs(-1.*x,z)
-1.0*x*y <------------------- expect z*y
```
