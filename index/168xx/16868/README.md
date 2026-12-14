# 16868: arity of Lambda is None

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16868](https://github.com/sympy/sympy/issues/16868) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-05-21 |
| **Updated** | 2019-05-22 |

## Body

```python
>>> arity(Lambda(x, x)) is None  --> expecting 1
True

>>> inspect.signature(Lambda(x, x))
<Signature (*args)>  --> why is this *args?
>>> inspect.signature(lambda x:x)
<Signature (x)>
```
