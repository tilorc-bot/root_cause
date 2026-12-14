# 21572: Piecewise after simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21572](https://github.com/sympy/sympy/issues/21572) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2021-06-04 |
| **Updated** | 2021-06-13 |

## Body

```
x = Symbol('x', real=True)
f = 2*sqrt(2)*3**(Integer(3)/4)*abs(x)**(Integer(3)/2)
df = f.diff(x) # 3*sqrt(2)*3**(3/4)*sqrt(Abs(x))*sign(x)
simplify(df) # Piecewise((0, Eq(x, 0)), (3*sqrt(2)*3**(3/4)*x/Abs(sqrt(x)), True))
```
