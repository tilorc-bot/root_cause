# 24346: factor with extension=True fails for rational expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24346](https://github.com/sympy/sympy/issues/24346) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2022-12-04 |
| **Updated** | 2022-12-05 |

## Body

Here `factor` with `extension=True` should use `Q(sqrt(2))` in which case this should factor and cancel:
```python
In [1]: factor((x**2 - 2)/(x + sqrt(2)), extension=True)
Out[1]: 
 2    
x  - 2
──────
x + √2
```
It succeeds if the extension is specified explicitly:
```python
In [2]: factor((x**2 - 2)/(x + sqrt(2)), extension=sqrt(2))
Out[2]: x - √2
```
