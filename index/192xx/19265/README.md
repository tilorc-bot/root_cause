# 19265: [Feature Request] Define Matrix Symbol as Function of Another Symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19265](https://github.com/sympy/sympy/issues/19265) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2020-05-07 |
| **Updated** | 2023-10-20 |

## Body

I've seen that its efficient to declare a MatrixSymbol of desired dimension (the dimension may be initially symbolic as well) and then get the explicit representation of that Matrix to perform operations on and then lambdify. 

This becomes difficult when the elements of the matrix depend on another symbolic variable. An example of a work around is listed below. For higher dimensional entities this obviously becomes tiresome and breaks down the general procedural elegance of sympy. 

```
t = sym.symbols('t')
x0 = sym.Function('x_0')(t)
x1 = sym.Function('x_1')(t)
x = sym.Matrix([x0, x1])
```

I am imagining something of the syntax: `sym.MatrixSymbol('x', 2, 1)(t)`.

If there is already a way to do this, I apologize for my oversight!
