# 18584: UnevaluatedExpr and commutative property

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18584](https://github.com/sympy/sympy/issues/18584) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-02-06 |
| **Updated** | 2020-02-07 |

## Body

I was suggested to open this bug in a question at [stackoverflow](https://stackoverflow.com/questions/60062134/sympy-unevaluatedexpr-and-commutative-property-keep-a-float-number-unevaluat).

I need to wrap a float number into an `UnevaluatedExpr` so that it will not be evaluated during expression manipulations. The problem is that expressions containing UnevaluatedExpr are non-commutative, thus I cannot use methods like `solve(), factor(), collect(), ...` otherwise they throw errors complaining about the non-commutative nature of the expression.

The following code shows that the expression is non-commutative because I used `UnevaluatedExpr`.

```
import sympy as sp
R, H = sp.symbols("R, H", real=True, positive=True)

Bg = (sp.pi / H)**2 + (sp.UnevaluatedExpr(2.405) / R)**2
print(Bg)
print(Bg.is_commutative)

>>> 2.405**2/R**2 + pi**2/H**2
>>> False
```
whereas the following code shows that the expression is commutative, though the float number was evaluated:

```
Bg = (sp.pi / H)**2 + (2.405 / R)**2
print(Bg)
print(Bg.is_commutative)

>>> 5.784025/R**2 + pi**2/H**2
>>> True
```
