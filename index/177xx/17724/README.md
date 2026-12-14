# 17724: some Float remain redundant zeros

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17724](https://github.com/sympy/sympy/issues/17724) |
| **State** | open |
| **Labels** | `Needs Decision`, `floats`, `printing` |
| **Opened** | 2019-10-13 |
| **Updated** | 2019-10-14 |

## Body

When I type:

```python3
>>> Float(24)/Float(7.5)
3.20000000000000

>>> Float(0.7)**2*8 
3.92000000000000

```

Instead it would be properly to display like this

```python3
>>> Float(24)/Float(7.5)
3.2
>>> Float(0.7)**2*8 
3.92
```
