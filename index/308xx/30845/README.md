# 30845: Poly.is_irreducible raises DomainError over complex domains (CC, QQ_I) instead of checking the degree

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30845](https://github.com/sympy/sympy/issues/30845) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2026-10-26 |
| **Updated** | 2026-12-07 |

## Body

When calling .is_irreducible on a polynomial with a complex domain (CC or QQ_I), SymPy raises a DomainError: factorization not supported over QQ_I.

According to the Fundamental Theorem of Algebra, any polynomial over CC is irreducible if and only if its degree is exactly 1. Instead of routing the polynomial through the heavy factorization engine (dmp_factor_list), is_irreducible should short-circuit and check the degree immediately if the domain is complex.
Code to reproduce:
python
```python
from sympy import symbols, Poly
x = symbols('x')
print(Poly(x**2 + 1, x, domain='CC').is_irreducible)
```
Expected behavior:
It should return False directly without failing, as the calculation over CC is trivial based on the degree.
