# 22454: Relational should not compare Expr with Relational

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22454](https://github.com/sympy/sympy/issues/22454) |
| **State** | open |
| **Labels** | `core`, `core.relational` |
| **Opened** | 2021-11-09 |
| **Updated** | 2021-11-13 |

## Body

This is from SO:
https://stackoverflow.com/questions/69902290/how-can-i-solve-a-sympy-equation-with-multiple-equals

It seems that Relational allows nested Relationals but this should probably be an error:
```python
In [26]: x, y, z = symbols('x, y, z')

In [27]: eq1 = Eq(x, y)

In [28]: eq2 = Eq(eq1, z)

In [29]: eq2
Out[29]: x = y = z

In [30]: eq2.lhs
Out[30]: x = y

In [31]: eq2.rhs
Out[31]: z

In [32]: srepr(eq2)
Out[32]: "Equality(Equality(Symbol('x'), Symbol('y')), Symbol('z'))"
```
The printed result in `Out[29]` suggests that this is a chained equality but it is not. It is also a completely invalid equality -> bug in printing.

I think that Eq should be changed to give false when the lhs and the rhs do not have the same kind e.g. a number cannot equal an inequality -> could be fixed in Relational.

This is somewhat complicated by the fact that Symbol is both Expr and Boolean at the same time but Eq should reject a comparison between Eq and Expr.

There's clearly also a bug in solve here:
```python
In [33]: solve(eq2, x)
Out[33]: [y + z]

In [34]: solve(eq2, y)
Out[34]: [x - z]

In [35]: solve(eq2, z)
Out[35]: [x - y]
```
Something in `solve` should be checking for invalid inputs somewhere.
