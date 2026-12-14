# 26817: Zero check has an inconsistent behavior in different versions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26817](https://github.com/sympy/sympy/issues/26817) |
| **State** | open |
| **Labels** | `Backwards Incompatibility`, `core`, `core.numbers` |
| **Opened** | 2024-07-15 |
| **Updated** | 2024-08-11 |

## Body

I found a difference between sympy 1.12 and 1.13.
```python
# for 1.12
>>> import sympy
>>> a = sympy.Number(0.0)
>>> a == 0
True
```
```python
# for 1.13
>>> import sympy
>>> a = sympy.Number(0.0)
>>> a == 0
False
```
But in different sympy versions, `sympy.Number(0)` always has the same behavior that equals 0.0.
```python
>>> import sympy
>>> a = sympy.Number(0)
>>> a == 0.0
True # for different sympy versions
```
Is this a regression or BC breaking change? It confused me that `sympy.Number(0.0) == 0` returns `False` for version 1.13.
