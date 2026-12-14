# 14220: Should be there both PolyRing and PolynomialRing?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14220](https://github.com/sympy/sympy/issues/14220) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-02-15 |
| **Updated** | 2019-02-26 |

## Body

It seems that they represent multivariate polynomial rings (elements of which are PolyElement's).  Is it intentional or some temporary state?  Probably, there should be one class for domain (i.e. PolynomialRing) and one class for elements.
