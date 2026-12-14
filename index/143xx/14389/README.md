# 14389: AlgebraicNumber should be a domain element?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14389](https://github.com/sympy/sympy/issues/14389) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-03-05 |
| **Updated** | 2019-02-26 |

## Body

I think, this was a mistake to make it an Expr.  The last class - represents very rough idea of mathematical expression, but AlgebraicNumber - much more structure-rich representation for elements of some *special* algebraic number field.  This also can't be a canonical way to represent algebraic numbers, because such a representation will not be unique (e.g. sqrt(2) is an element of Q(sqrt(2)) and Q(sqrt(2) + sqrt(3))).

Probably, this should be a subclass of the DomainElement (ANP will be deprecated), much like ModularInteger or PolyElement.  And it shouldn't be in a hierarchy, derived from Basic.
