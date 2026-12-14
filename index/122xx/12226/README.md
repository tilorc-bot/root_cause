# 12226: solve system solution depends on the definition of the symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12226](https://github.com/sympy/sympy/issues/12226) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2017-02-27 |
| **Updated** | 2019-03-12 |

## Body

It appears that the same system is compatible or not depending on how we choose the symbols:
For instance, the sytem Q is compatible:

```
>>> a, b, c, d, e, u, v = symbols('a b c d e u v')
>>> Q = b*v + c*u - e, u + v, d*v + a*u - 1, -b*a + b + d*c - d - c + a
>>> print solve(Q, complex = True, manual = True)
[{c: d*e - e - e/v + 1, u: -v, b: d*e - e + 1, a: d - 1/v}]
```
whereas the same system seems to have  no complex solution when we substitute  the symbols (a, b, c, d, e, u, v) by  (b_26, b_14, b_24, b_16, b_34, u_1, v_1):
```
>>> b_26, b_14, b_24, b_16, b_34, u_1, v_1 = symbols('b_26 b_14 b_24 b_16 b_34 u_1 v_1')
>>> Q = b_14*v_1 + b_24*u_1 - b_34, u_1 + v_1, b_16*v_1 + b_26*u_1 - 1, -b_14*b_26 + b_14 + b_16*b_24 - b_16 - b_24 + b_26
>>> print solve(Q, complex = True, manual = True)
[]
```
I would like to try to solve this Issue, but I could use some guidance.

