# 26946: Wrong behavious of array_derive for PermuteDims

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26946](https://github.com/sympy/sympy/issues/26946) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-08-11 |
| **Updated** | 2024-08-11 |

## Body

I was playing with the `sympy.tensor.array.expressions` module and I found a small bug. When doing array derivatives to a PermuteDims object:

```python
from sympy.tensor.array.expressions import array_derive, ArraySymbol, ArrayTensorProduct, PermuteDims

A = ArraySymbol("A", (3, 3))
B = ArraySymbol("B", (3, 3))
x = ArraySymbol("x", (3,))
X = ArrayTensorProduct(x, x)

array_derive(A, x)  # ZeroArray(3, 3, 3)
array_derive(PermuteDims(A, (1, 0)), x)  # ValueError: Permutation size must be the length of the shape of expr

array_derive(X, x)  # ArrayAdd(ArrayTensorProduct(I, x), PermuteDims(ArrayTensorProduct(I, x), (1 2)))
array_derive(PermuteDims(X, (1, 0)), x)  # ValueError: Permutation size must be the length of the shape of expr

array_derive(A, B)  # ￼ZeroArray(3, 3, 3, 3)
array_derive(PermuteDims(A, (1, 0)), B)  # ZeroArray(3, 3, 3, 3)
array_derive(A, A)  # PermuteDims(ArrayTensorProduct(I, I), (3)(1 2))
array_derive(PermuteDims(A, (1, 0)), A)  # PermuteDims(ArrayTensorProduct(I, I), (1 2 3))
```

The bug occurs whenever the differentiation variable is a vector, but not with a rank 2 Array.
> https://github.com/sympy/sympy/blob/ac4bf6e164b02e95b9600924421d59486380c27c/sympy/tensor/array/expressions/arrayexpr_derivatives.py#L177-L181

From the code, I understand that it assumes precisely that we are differentiating w.r.t. a rank 2 array. This should be easy to fix with:
```diff
@@ -177,7 +177,9 @@ def _(expr: ArrayAdd, x: Expr):
 @array_derive.register(PermuteDims)
 def _(expr: PermuteDims, x: Expr):
     de = array_derive(expr.expr, x)
-    perm = [0, 1] + [i + 2 for i in expr.permutation.array_form]
+    rank_x = len(get_shape(x))
+    perm = list(range(rank_x))
+    perm += [i + rank_x for i in expr.permutation.array_form]
     return _permute_dims(de, perm)
```
