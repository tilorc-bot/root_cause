# 23015: evalf influenced by presence of symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23015](https://github.com/sympy/sympy/issues/23015) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2022-02-04 |
| **Updated** | 2022-02-05 |

## Body

```python
>>> zz = -32*cos(pi/14)*cos(2*pi/7) - 32*sin(3*pi/14)*cos(3*pi/14) + 32*cos(3*pi/14)*cos(2*pi/7) + 32*sin(3*pi/14)*cos(pi/14)
>>> trigsimp(zz)
0
>>> zz.n(4)
0.e-119
>>> (x*zz).n(4)
-0.0001221*x  <---- I was not expecting that
```
