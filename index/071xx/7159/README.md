# 7159: Wrong result for integrate(1/(x - y), (x, y - 1, y + 1))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7159](https://github.com/sympy/sympy/issues/7159) |
| **State** | open |
| **Labels** | `imported`, `integrals` |
| **Opened** | 2013-10-20 |
| **Updated** | 2019-04-15 |

## Body

```
>>> x, y = symbols('x y')
>>> integrate(1/(x - y), (x, y - 1, y + 1)) 
-I*pi
```
The function has a pole at a. The integral has a Cauchy principal value of zero. Returned value should be 0.
