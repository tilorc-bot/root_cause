# 28087: Issue with lambdify and Array expressions involving Sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28087](https://github.com/sympy/sympy/issues/28087) |
| **State** | open |
| **Labels** | `tensor`, `utilities.lambdify` |
| **Opened** | 2025-05-24 |
| **Updated** | 2026-11-28 |

## Body

Hello everyone,

I’m having an issue lambdifying an array expression in SymPy when it involves a Sum, and I can’t figure out why. I tried using Sympy 1.13.3 and 1.14.0 and it happens in both. 

This works correctly:
```
import sympy 
i,j,k,J = sympy.symbols('i j k J', integer=True, positive=True)
M = sympy.IndexedBase('M', shape=(J,J))
x = sympy.IndexedBase('x', shape=(J))

expr = sympy.Sum(M[j,k] * x[j], (j, 0, J-1))
array_expr = convert_indexed_to_array(expr, [j])
lambda_expr = sympy.lambdify((M, x), array_expr, modules='numpy')
```

This generates:
```
def _lambdifygenerated(M, x):
    return einsum("a,ab->b", x,M)
```


However, when I modify the expression to multiply by something that shares an index with the sum, like

```
expr = x[k]*sympy.Sum(M[j,k] * x[j], (j, 0, J-1))
array_expr = convert_indexed_to_array(expr, [j])
lambda_expr = sympy.lambdify((M, x), array_expr, modules='numpy')
```

The generated function becomes:
```
def _lambdifygenerated(M, x):
    return einsum("a,a,bc->bca", einsum("a,b,ac->bc", x,x,M))
```

But this fails at runtime, because the first einsum expects two inputs but receives only one.

I tried using different indexes and that seems to help, but then I adds a new dimension to my Array. I could use an ArrayDiagonal and get my expected result, but this is inside a more complicated expression and I don't know  how to insert ArrayDiagonal in an Indexed expression. 

Using different index names helps avoid this issue, but then the resulting array expression gains an extra dimension, which I do not want. Using ArrayDiagonal would help to keep the dimensions aligned and achieve the expected result, but since this expression is part of a much larger and more complex expression, I don’t know how to manually insert an ArrayDiagonal when starting from Indexed expressions.

Therefore, my questions are: 
- Why does this happen?
- Any easy fix for this?
- If not, how can I force an `ArrayDiagonal` instruction in an Indexed expression?

Many thanks for your help. 
