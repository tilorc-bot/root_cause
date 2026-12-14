# 26972: WildFunction Causes Argument Loss in Definite Integral Replacement with replace

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26972](https://github.com/sympy/sympy/issues/26972) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2024-08-17 |
| **Updated** | 2024-09-14 |

## Body

When using SymPy's `replace` method with `WildFunction` and `Wild` symbols in **definite integrals**, function arguments are sometimes replaced with `_0`, leading to incorrect substitutions. This issue does not occur with **indefinite integrals**, where the function arguments are correctly preserved.

1. **Definite Integral:**

```python
import sympy as sp

# Symbols and functions
beta = sp.Symbol('\\beta')
x, y = sp.symbols("x y")
p, q = sp.Wild("p"), sp.Wild("q")
w1, w2 = sp.WildFunction('w1'), sp.WildFunction('w2')

# Define definite integral expression
definite_ex = sp.Integral((x**3) + sp.sin(beta) + sp.cos(y), (y, -sp.oo, sp.oo), x)

# Pattern and replacement
pattern = sp.Integral(p**q + w1 + w2, (y, -sp.oo, sp.oo), x)
replacement = sp.Integral(p**q + (w1 * w2), (y, -sp.oo, sp.oo), x)

# Match and replace
matched = definite_ex.match(pattern)
new_definite_expr = definite_ex.replace(pattern, replacement)

print("Matched parts (Definite Integral):", matched)
print("After replacement (Definite Integral):", new_definite_expr)
```
**Expected Behavior:**
The arguments of the functions (`y` in this case) should be preserved in both definite and indefinite integrals during the replacement process.

$$ \int\int\limits_{-\infty}^{\infty} \left(x^{3} + \sin{\left(\beta \right)} \cos{\left(y \right)}\right)\ dy\ dx $$

**Actual Behavior:**
The argument of `cos(y)` is replaced with `_0`:

$$ \int\int\limits_{-\infty}^{\infty} \left(x^{3} + \sin{\left(\beta \right)} \cos{\left(_0 \right)}\right)\ dy\ dx $$


2. **Indefinite Integral:**

```python
# Define indefinite integral expression
indefinite_ex = sp.Integral((x**3) + sp.sin(beta) + sp.cos(y), y, x)

# Match and replace
matched = indefinite_ex.match(pattern)
new_indefinite_expr = indefinite_ex.replace(pattern, replacement)

print("Matched parts (Indefinite Integral):", matched)
print("After replacement (Indefinite Integral):", new_indefinite_expr)
```

for indefinite integrals it works as expected:

$$ \iint \left(x^{3} + \sin{\left(\beta \right)} + \cos{\left(y \right)}\right)\, dy\, dx $$


This issue seems **specific to definite integrals**, possibly due to how SymPy handles the variable `y` as both a function argument and a differential element. Indefinite integrals do not show this problem.


- SymPy version: 1.12

