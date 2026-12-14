# 22151: Solve() in fractional exponents

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22151](https://github.com/sympy/sympy/issues/22151) |
| **State** | open |
| **Labels** | `Performance`, `solvers` |
| **Opened** | 2021-09-24 |
| **Updated** | 2021-09-24 |

## Body

I have tried to execute the following piece of code:
```python
L = symbols('L')
Mstar = symbols('M')
Z = symbols('Z')

expr = Mstar**(Rational(71,13)) * Z**(-Rational(14,13)) - L
solve(expr, Mstar)
```
And it hangs. It seems that solving equations with fractional exponents doesn't work.
