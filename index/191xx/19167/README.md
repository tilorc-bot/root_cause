# 19167: Piecewise simplification enhancement

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19167](https://github.com/sympy/sympy/issues/19167) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `simplify` |
| **Opened** | 2020-04-22 |
| **Updated** | 2020-04-22 |

## Body

It would be great if the `piecewise_simplify` function could simplify cases implying `Abs`:
```python
e0 = Piecewise((-x, x < 0), (x, x >= 0)) 
e1 = Piecewise((a ** (-x), x < 0), (a ** x, x >= 0))
...
```
into
```python
e0 = Abs(n)
e1 = a**Abs(x)
...
```
More generally: simplify `Piecewise((f(-x), x < 0), (f(x), x >= 0)` to `f(Abs(x))`.


