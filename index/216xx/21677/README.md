# 21677: Implicit multiplication for latex parsing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21677](https://github.com/sympy/sympy/issues/21677) |
| **State** | open |
| **Labels** | `parsing`, `parsing.latex` |
| **Opened** | 2021-06-28 |
| **Updated** | 2021-06-30 |

## Body

The latex parsers cannot fully deal with implicit multiplication. This impedes further computation or comparison respectively.

**Good case:**

```python3
>>> parse_latex("\\frac{1}{xz}")
1/(x*z)
```


**Bad case:**
```python3
>>> e = parse_latex("\\frac{1}{x(y-z)}")
>>> e
1/x(y - z)
>>> type(e.base)
>>> x
>>> e.base.args
(y - z,)
```

expected output by the parser: `1/(x*(y - z))`

---

For the fraction case I think a hacky workaround could be:

```diff
diff --git a/sympy/parsing/latex/_parse_latex_antlr.py b/sympy/parsing/latex/_parse_latex_antlr.py
index 2e4a45ad20..40147faffd 100644
--- a/sympy/parsing/latex/_parse_latex_antlr.py
+++ b/sympy/parsing/latex/_parse_latex_antlr.py
@@ -382,6 +382,12 @@ def convert_frac(frac):

     expr_top = convert_expr(frac.upper)
     expr_bot = convert_expr(frac.lower)
+
+    from sympy.parsing.sympy_parser import (parse_expr, standard_transformations, implicit_multiplication)
+    transformations = standard_transformations + (implicit_multiplication,)
+
+    expr_bot = parse_expr(str(expr_bot), transformations=transformations, evaluate=False)
+
     inverse_denom = sympy.Pow(expr_bot, -1, evaluate=False)
     if expr_top == 1:
         return inverse_denom
```

However, I'm not enough familiar with the code base. Also, I don't really like stringifying and re-parsing.

Nevertheless, I wonder if we could not make efficient use of the `implicit_multiplication` transformer used by the sympy parser and enrich the latex parser with its functionality?
 
Otherwise how could we make sure the latex parser does handle implicit multiplication consistently in fractions and other terms?

---

I considered https://github.com/sympy/sympy/issues/21537 being related and thought the proposed fix could be similarly applied for this issue. However, it seems to me the denominator is not properly parsed in any sympy relevant object. Hence, I did not see how to solve this in the printer class as suggested and fixed in the other issue.
