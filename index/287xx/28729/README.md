# 28729: Inconsistency in evaluation of `0**(...)` with terms involving `Relational` expressions in the exponent

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28729](https://github.com/sympy/sympy/issues/28729) |
| **State** | open |
| **Labels** | `NonCommutative`, `core` |
| **Opened** | 2025-12-09 |
| **Updated** | 2025-12-30 |

## Body

There seems to be an inconsistency in how SymPy evaluates expressions involving powers of zero where a function taking a `Relational` in the exponent is being subtracted. For example, in the example below, direct construction keeps the expression symbolic (which is the behavior I would have expected) while substitution produces a Nan for the same exponent. I tried this in Python 3.12 with sympy 1.14.0 and the current master branch and got the same result.

```python
import sympy as sp
print(sp.__version__)

x, y, z = sp.symbols('x y z')
F = sp.Function('F')

expr1 = 0**(1 - F(x < 1))
print(expr1) # prints 0**(1 - F(x < 1))

expr2 = 0**(1 - y).subs(y, F(z < 1))
print(expr2) # prints nan
```


