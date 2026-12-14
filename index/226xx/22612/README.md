# 22612: sub needs to watch out for 0 * oo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22612](https://github.com/sympy/sympy/issues/22612) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-12-06 |
| **Updated** | 2022-04-02 |

## Body

```python
>>> (x*(1+log(x))).subs(x,0)
nan
>>> (x*(y+log(x))).subs(x,0)  # this used to give nan, too
0
```
