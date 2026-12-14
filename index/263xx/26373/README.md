# 26373: solving systems of trigonometric functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26373](https://github.com/sympy/sympy/issues/26373) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2024-03-18 |
| **Updated** | 2024-09-16 |

## Body

When solving a system like `[cos(x) - 3/S(5), cos(2*x) - y]` solutions written in terms of trig functions could be simplified better:
```python
>>> sol=solve([i.rewrite(exp) for i in [cos(x)-3/S(5),cos(2*x)-y]]); sol  # rewritten in terms of exp before solving
[{y: cos(2*I*(log(5) - log(3 - 4*I))), x: I*(log(5) - log(3 - 4*I))}, {y: cos(2*I*(log(5) - log(3 + 4*I))), x: I*(log(5) - log(3 + 4*I))}]
>>> _[0][y].rewrite(exp).rewrite(cos).expand() # cos has log inside
-7/25
>>> solve([cos(x)-3/S(5),cos(2*x)-y])  # not rewritten before solving
[{x: -acos(3/5) + 2*pi, y: cos(2*acos(3/5))}, {x: acos(3/5), y: cos(2*acos(3/5))}]
>>> S('cos(2*acos(3/5))').expand(trig=True)  # cos has acos inside
-7/25
```
