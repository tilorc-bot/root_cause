# 19570: Factorization of polynomials over symbolic roots with combined square roots

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19570](https://github.com/sympy/sympy/issues/19570) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-06-16 |
| **Updated** | 2023-03-16 |

## Body

The `factor` function failed to factorize a polynom with symbolic coefficient when the identity `a**x + a**y = a**(x + y)` is applied from left to right. It’s like `factor` is unable to *undo* this identity, *i.e.* appy it from right to left.

Here is a minimal example :
```python
Python 3.8.1 (v3.8.1:1b293b6006, Dec 18 2019, 14:08:53)
[Clang 6.0 (clang-600.0.57)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> z, a = symbols('z a')
>>> poly = expand((z - sqrt(a))*(z - sqrt(a)), z)
>>> poly
-2*sqrt(a)*z + a + z**2
>>> factor(poly, z)
-2*sqrt(a)*z + a + z**2
```
even though the factorization works with the less degenerate case :
```python
>>> b = symbols('b')
>>> poly = expand((z - sqrt(a))*(z - sqrt(b)), z)
>>> poly
sqrt(a)*sqrt(b) - sqrt(a)*z - sqrt(b)*z + z**2
>>> factor(poly, z)
(-sqrt(a) + z)*(-sqrt(b) + z)
```

PS I first created a [question on stackoverflow](https://stackoverflow.com/questions/62371772) and someone advised me to create an issue as it could be a bug.


