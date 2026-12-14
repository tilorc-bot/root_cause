# 26846: powsimp does not combine `exp(A)*exp(B)` into `exp(A+B)` if B is an `UnevaluatedExpr`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26846](https://github.com/sympy/sympy/issues/26846) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-07-21 |
| **Updated** | 2024-07-21 |

## Body

I would expect `powsimp` to combine factors `exp(subexprA)*exp(subexprB)` into `exp(subexprA+subexprB)` in all cases. However, it fails to do so whenever either `subexprA` or `subexprB` are `UnevaluatedExpr`s.

Full reproducer:
```
import sympy

expr1 = sympy.sympify("exp(T)")
expr2 = sympy.UnevaluatedExpr(sympy.sympify("T"))
old_expr = expr1 * sympy.Pow(sympy.E, expr2)
simplified_expr = sympy.powsimp(old_expr)

print("old expr:", sympy.srepr(old_expr))
print("simplified expr:", sympy.srepr(simplified_expr))
```

Actual output:
```
old expr: Mul(exp(Symbol('T')), exp(UnevaluatedExpr(Symbol('T'))))
simplified expr: Mul(exp(Symbol('T')), exp(UnevaluatedExpr(Symbol('T'))))
```

Expected output:
```
old expr: Mul(exp(Symbol('T')), exp(UnevaluatedExpr(Symbol('T'))))
simplified expr: Mul(exp(Add(Symbol('T')), UnevaluatedExpr(Symbol('T')))))
```
