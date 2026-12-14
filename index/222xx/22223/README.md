# 22223: inconsistency in lambdified complex sign function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22223](https://github.com/sympy/sympy/issues/22223) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2021-10-05 |
| **Updated** | 2021-10-05 |

## Body

sympy.lambdify() leads to an inconsistency with the complex sign function:


```
import sympy as sy

x = sy.Symbol('x')

expr1 = sy.sign(x)
expr2 = x / sy.Abs(x)
```

Both expressions represent numerically equivalent expression in sympy as can be demonstrated by comparing
`expr1.subs(x, sy.I+1).evalf()` and `expr2.subs(x, sy.I+1).evalf()` which both return 0.707106781186548 + 0.707106781186548*I.

The results of the corresponding lambdified functions however differ:
`sy.lambdify(x, expr1)(1+1j)` returns (1+0j) while
`sy.lambdify(x, expr2)(1+1j)` returns (0.7071067811865475+0.7071067811865475j).

sympy version 1.8, 
python version 3.8.10
