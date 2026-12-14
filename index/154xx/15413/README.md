# 15413: rootof fails for polynomial with irrational coefficients

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15413](https://github.com/sympy/sympy/issues/15413) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-10-22 |
| **Updated** | 2019-01-30 |

## Body

I found this while looking at #15408 

The `rootof` function fails for a polynomial with irrational coefficients over the `EX` and `CC domains:

```julia
In [10]: rootof(Poly(sqrt(2)*x**3 + x, x), 0)
...
/space/enojb/current/sympy/sympy/sympy/polys/rootoftools.py in __new__(cls, f, x, index, radicals, expand)
    355 
    356         if not dom.is_ZZ:
--> 357             raise NotImplementedError("CRootOf is not supported over %s" % dom)
    358 
    359         root = cls._indexed_root(poly, index)

NotImplementedError: CRootOf is not supported over EX

In [11]: rootof(Poly(sqrt(2)*x**3 + x, x, domain='CC'), 0)
...
/space/enojb/current/sympy/sympy/sympy/polys/domains/complexfield.py in get_exact(self)
    102     def get_exact(self):
    103         """Returns an exact domain associated with ``self``. """
--> 104         raise DomainError("there is no exact domain associated with %s" % self)
    105 
    106     def gcd(self, a, b):

DomainError: there is no exact domain associated with CC
```

I don't know if either of those should be considered a bug in `rootof` but `roots` can find the roots just fine:
```julia
In [2]: roots(Poly(sqrt(2)*x**3 + x, x))
Out[2]: 
⎧        3/4        4 ___        ⎫
⎪      -2   ⋅ⅈ      ╲╱ 2 ⋅√2⋅ⅈ   ⎪
⎨0: 1, ────────: 1, ──────────: 1⎬
⎪         2             2        ⎪
⎩                                ⎭
```
