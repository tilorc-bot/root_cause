# 20857: True sparse poly representation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20857](https://github.com/sympy/sympy/issues/20857) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-01-24 |
| **Updated** | 2026-12-12 |

## Body

I don't know if there's already an issue for this but there are two points that are absolutely fundamental in sympy:

1. We need to move Poly to the sparse rather than dense representation of polynomials (see the putative docs in  #20637 for background). This is known and referred to in many places but I don't know if there is a specific issue for it.
2. The sparse implementation is not truly sparse (what I want to talk about here).

When working on e.g. #20780 I have run into performance problems with the "sparse" implementation of polynomials. An example is:
```python
In [2]: %time K = QQ[symbols('x:10000')]
CPU times: user 3.68 s, sys: 466 ms, total: 4.15 s
Wall time: 4.16 s
```
Why is it so slow just to create the domain K here? The answer is that the sparse representation is sparse in the number of nonzero terms in a polynomial expression but is not sparse in the number of generators.

The dense representation of a polynomial like `x**2 + 2*x + 1` is a list like `[1, 2, 1]`. The sparse representation is a dict like `{(2,): 1, (1,): 2, (0,): 1}`. The keys of the dict are tuples representing the powers of the "monomials". In the case of a multivariate polynomial like "x**2*y + x" the sparse representation would be `{(1, 0): 1, (2, 1): 1}`. This is "sparse" when the number of nonzero terms is much less than something like `N**M` where `N` is the number of generators (symbols) and `M` is the max degree (power) of each generator.

However the sparse representation is not sparse when there are a large number of generators e.g.:
```python
In [7]: dict(QQ[symbols('x:10')].one)
Out[7]: {(0, 0, 0, 0, 0, 0, 0, 0, 0, 0): mpq(1,1)}

In [8]: dict(QQ[symbols('x:20')].one)
Out[8]: {(0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0): mpq(1,1)}
```
Hopefully you can see what would happen with 1000 generators.

So the sparse representation is a dict mapping from a monomial to a coefficient. This is efficient (compared to the dense format) when most monomials are not part of the polynomial. However it is not efficient when there are a large number of generators and most symbols have exponent `0` in the monomial.

A poly domain object has a `gens` attribute:
```python
In [13]: QQ[x, y, z].gens[0]
Out[13]: x

In [14]: dict(QQ[x, y, z].gens[0])
Out[14]: {(1, 0, 0): mpq(1,1)}
```
The gens are a "monomial basis" for the polynomial ring. Just creating this basis is a quadratic operation in `N` if `N` is the number of generators for the polynomial ring: we need to create `N` tuples each of size `N`. That's why it is slow to create `K[x1, x2, ...]`.

One possible improvement would be making `K.gens` a lazily generated sequence. Really though we need a representation of polynomial rings `K[x1, x2, ...]` that is truly sparse so that the size of the monomials does not depend on the number of generators.

I think that it would be really good if we could explain in terms that are as clear as possible what it is that should be done e.g. how exactly would you make Poly use a sparse representation? What are the barriers making it difficult to just do that right now?
