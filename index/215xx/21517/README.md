# 21517: `parse_latex` introduces unnecessary factor of -1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21517](https://github.com/sympy/sympy/issues/21517) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2021-05-24 |
| **Updated** | 2023-09-12 |

## Body

```python
>>> from symyp.parsing.latex import parse_latex
>>> srepr(parse_latex('1 - 2*(x + 1))'))
"Add(Integer(1), Mul(Integer(-1), Integer(2), Add(Symbol('x'), Integer(1))))"
>>> srepr(parse_latex('-3.14'))
"Mul(Integer(-1), Float('3.1400000000000001', precision=53))"
```

The solution to the first expression would involve using `_keep_coeff(S.NegativeOne, mul)` in a `convert_mul` routine that is similar to the `convert_add` routine.

The solution to the second issue involves 
```diff
diff --git a/sympy/parsing/latex/_parse_latex_antlr.py b/sympy/parsing/latex/_parse_latex_antlr.py
index ca50b4958a..2e4a45ad20 100644
--- a/sympy/parsing/latex/_parse_latex_antlr.py
+++ b/sympy/parsing/latex/_parse_latex_antlr.py
@@ -164,11 +164,8 @@ def convert_unary(unary):
         return convert_unary(nested_unary)
     elif unary.SUB():
         numabs = convert_unary(nested_unary)
-        if numabs == 1:
-            # Use Integer(-1) instead of Mul(-1, 1)
-            return -numabs
-        else:
-            return sympy.Mul(-1, convert_unary(nested_unary), evaluate=False)
+        # Use Integer(-n) instead of Mul(-1, n)
+        return -numabs
     elif postfix:
         return convert_postfix_list(postfix)
```
