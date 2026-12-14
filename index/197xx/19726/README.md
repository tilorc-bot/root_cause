# 19726: Simplifying algebraic expressions to rational numbers or simple radical expressions if possible

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19726](https://github.com/sympy/sympy/issues/19726) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-07-07 |
| **Updated** | 2020-07-11 |

## Body

The 3 (real) roots of the polynomial `x^3 - 3x + 1` sum up to `0`. Currently there does not seem to be a function in sympy that is able to simplify the sum directly:
```python
>>> from sympy import *
>>> from sympy.abc import x
>>> rr = real_roots(x**3 - 3*x + 1)
>>> simplify(sum(rr))
CRootOf(x**3 - 3*x + 1, 0) + CRootOf(x**3 - 3*x + 1, 1) + CRootOf(x**3 - 3*x + 1, 2)
>>> minimal_polymial(sum(rr))
_x
```
But the minimal polynomial is `x`, from which we can conclude that the sum is actually `0`.

Looking at the minimal polynomial of a real algebraic number makes it even possible to check if it can be represented more generally as `q1 +/- root(q2,n)`, where `q1`, `q2` are rationals and `n` is an integer greater or equal to `2`. Requesting `q2 >= 0` should make this representation even unique.

It would be helpful to have such a function that computes this simple radical expression of a real algebraic number, if possible. That would also do simplifications as asked for in e.g. https://stackoverflow.com/questions/61860709: `14/(-root(50,3)-2+root(20,3))` -> `-20**(1/3) - 2`
