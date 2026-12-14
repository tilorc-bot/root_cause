# 31757: `simplify` incorrectly reorders noncommutative factors in the presence of a binomial coefficient

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31757](https://github.com/sympy/sympy/issues/31757) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-13 |
| **Updated** | 2026-12-13 |

## Body



```python
from sympy import symbols, binomial, simplify

a, b = symbols('a b', commutative=False)
n, k = symbols('n k', integer=True, positive=True)

print(simplify(a*b*a))
print(simplify(binomial(n, k)*a*b*a))
```

Output:

```python
a*b*a
binomial(n, k)*a**2*b
```

Multiplying by a scalar binomial coefficient should not change the order of the noncommutative factors.

This gives an incorrect mathematical result. For example, take

$$
A = \begin{pmatrix}0&1\\0&0\end{pmatrix},
\qquad
B = \begin{pmatrix}0&0\\1&0\end{pmatrix}.
$$

Then $ABA=A$, whereas $A^2B=0$. Taking $n=3$ and $k=1$, the original expression evaluates to $3A$ and the simplified expression evaluates to the zero matrix.


### Cause

The problem can also be reproduced directly with `combsimp`:

```python
from sympy import combsimp

combsimp(binomial(n, k)*a*b*a)
# binomial(n, k)*a**2*b
```

In [`_gamma_as_comb`](https://github.com/sympy/sympy/blob/0e56a08d97dfbf19efe1c788a0aabe71c7a2fc25/sympy/simplify/combsimp.py#L73), the entire product is converted to a dictionary of powers using `rv.as_powers_dict()`. This loses the ordering of noncommutative factors. When the factorials are converted back into a binomial coefficient, the product is reconstructed from that dictionary.

### Suggested fix

Apply the factorial-to-binomial conversion only to the commutative part of the product, preserving the remaining factors in their original order.

```diff
diff --git a/sympy/simplify/combsimp.py b/sympy/simplify/combsimp.py
--- a/sympy/simplify/combsimp.py
+++ b/sympy/simplify/combsimp.py
@@ -70,6 +70,9 @@ def _gamma_as_comb(expr):
     def f(rv):
         if not rv.is_Mul:
             return rv
+        if not rv.is_commutative:
+            c, nc = rv.args_cnc()
+            return Mul(f(Mul(*c)), *nc)
         rvd = rv.as_powers_dict()
         nd_fact_args = [[], []] # numerator, denominator
```

This also retains the ability to simplify factorial ratios in expressions containing noncommutative factors.

### Regression test

In `sympy/simplify/tests/test_combsimp.py`:

```python
def test_combsimp_noncommutative_order():
    from sympy.simplify.simplify import simplify
    a, b = symbols('a b', commutative=False)
    n, k = symbols('n k', integer=True, positive=True)
    expr = binomial(n, k)*a*b*a
    assert combsimp(expr) == expr
    assert simplify(expr) == expr
    assert combsimp(factorial(n)*a*b*a/(factorial(k)*factorial(n-k))) == expr
```


