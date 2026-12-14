# 25657: make Float(0)*1 return Float(0) instead of 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25657](https://github.com/sympy/sympy/issues/25657) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-09-08 |
| **Updated** | 2024-01-28 |

## Body

When #25614 goes in, and `Float(0) != 0`, it will be good to retain the `Float(0)` for expressions that are currently collapsing to 0.

This is right
```python
>>> x**Float(0)
x**0.0
>>> Float(0)+1
1.00000000000000
```
This should be `Float(0)`
```python
>>> Float(0)*1
0
```
Also, should 
a. `Float(0) + x` be `0.0 + x` or `1.0*x`?
b. `Float(0)+3*x` be `0.0 + 3*x` or `3.0*x`

And `3*x - 3.0*x` should be `0.0`
