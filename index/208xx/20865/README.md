# 20865: Floor not simplifying/evaluating final answer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20865](https://github.com/sympy/sympy/issues/20865) |
| **State** | open |
| **Labels** | `Needs Decision`, `functions`, `simplify` |
| **Opened** | 2021-01-27 |
| **Updated** | 2022-01-22 |

## Body

```py
In [1]: from sympy import __version__

In [2]: __version__
Out[2]: '1.8.dev'

In [3]: t = sqrt(3) + 1

In [4]: r = (1 / t).simplify()

In [5]: s = t - 1 / r

In [6]: s
Out[6]: 
     1             
- ──────── + 1 + √3
    1   √3         
  - ─ + ──         
    2   2          

In [7]: s.simplify()
Out[7]: 0

In [8]: floor(s)
Out[8]: 
     1             
- ──────── + 1 + √3
    1   √3         
  - ─ + ──         
    2   2          

In [9]: ceiling(s)
Out[9]: 
     1             
- ──────── + 1 + √3
    1   √3         
  - ─ + ──         
    2   2          

In [10]: frac(s)
Out[10]: 0
```
It would be nice to have `floor(s)` and `ceiling(s)` output 0.
