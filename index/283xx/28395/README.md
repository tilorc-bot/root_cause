# 28395: Division of PolyElement with `a / b`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28395](https://github.com/sympy/sympy/issues/28395) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2025-09-12 |
| **Updated** | 2026-11-02 |

## Body

In the PR gh-28310 the PolyElement methods are rearranged a bit to make the code more type-safe and to make it easier to split out some methods for future subclasses that wrap python-flint. One thing I realised looking at it though is that the behaviour of division with `a / b` is not well defined for PolyElement currently:
```python
In [1]: D = ZZ

In [2]: R = D[x]

In [3]: xp = R.gens[0]

In [4]: type(xp)
Out[4]: sympy.polys.rings.PolyElement

In [5]: xp.ring
Out[5]: Polynomial ring in x over ZZ with lex order

In [6]: xp
Out[6]: x

In [7]: xp / xp
Out[7]: 1

In [8]: xp / (2*xp)
...
ExactQuotientFailed: 2*x does not divide x

In [9]: xp / 2
Out[9]: 0

In [10]: xp / (2*D.one)
Out[10]: 0

In [11]: xp / (2*R.one)
...
ExactQuotientFailed: 2 does not divide x
```
The difference is that dividing two polynomials uses `exquo` whereas dividing a polynomial by an element of the coefficient domain uses Euclidean-type division (like `a // b`).

In SymPy 1.13 both cases would use Euclidean-type division:
```python
In [5]: xp / (2*R.one)
Out[5]: 0

In [6]: xp / (2*D.one)
Out[6]: 0
```
I changed that though in eac9a55bb69f8cca9f45c18abedcb8554231c916 from gh-27577 so that the 1.14 behaviour is as shown above.

I think that the older Euclidean-type division is a hangover from Python 2 because in Python 2 that is how integers divide but then division was split into true division `a / b` and floor division `a // b`. It makes more sense now for true division to use `exquo` but it should be handled consistently for division by the coefficient domain as well as division by a polynomial.

There have not been any complaints about that change in behaviour in 1.14 so I guess not much depends on it. SymPy's own code does not generally use `a / b` to divide polynomials or elements of non-field domains although exactly when `a // b` and `a % b` are available is not always well defined.

I think an `exquo_ground` method should be added to `PolyElement` and it should be used in `__truediv__` and `__rtruediv__` when the other operand is coercible to the coefficient domain.
