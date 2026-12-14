# 23049: latex like min and max options for pretty_print

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23049](https://github.com/sympy/sympy/issues/23049) |
| **State** | open |
| **Labels** | `printing.pretty` |
| **Opened** | 2022-02-09 |
| **Updated** | 2022-02-09 |

## Body

It would be convenient to have these optional arguments for pretty_print to handle large and small numbers. Currently with latex we have -

```python
In [17]: latex(10.**10)
Out[17]: '10000000000.0'

In [18]: latex(10.0**10, max=2)
Out[18]: '1.0 \\cdot 10^{10}'
```
