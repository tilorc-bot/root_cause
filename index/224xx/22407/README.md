# 22407: Tuple allows list (non-SymPy) to be an arg

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22407](https://github.com/sympy/sympy/issues/22407) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-11-02 |
| **Updated** | 2021-11-02 |

## Body

```python
>>> Tuple([1,2],3)
([1, 2], 3)
>>> type(_[0])
<class 'list'>
```
This breaks with the requirement that all Basic args should be Basic. So either we need to reject list as an arg or make a List class which might just subclass from Tuple and print differently.
