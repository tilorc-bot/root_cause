# 27008: Rewrite solve handling of underdetermined systems

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27008](https://github.com/sympy/sympy/issues/27008) |
| **State** | open |
| **Labels** | `Performance`, `solvers`, `solvers.solve` |
| **Opened** | 2024-08-27 |
| **Updated** | 2026-12-12 |

## Body

We should consider whether this piece of code can be completely rewritten:
https://github.com/sympy/sympy/blob/28c622d943072bb24d198d323ce8694b006e8960/sympy/solvers/solvers.py#L1869-L1896
So we have a branch that we go into if there are more symbols than equations so we have an underdetermined system and our expectation is that we will be able to find some subset of the symbols to make it not underdetermined. This loops over all possible subsets calling `solve_poly_system` (which cannot handle positive dimensional systems) for each one. The number of subsets can be enormous though:
```python
In [4]: from sympy.utilities.iterables import subsets

In [5]: list(subsets([x, y, z], 2))
Out[5]: [(x, y), (x, z), (y, z)]

In [11]: len(list(subsets(symbols('x:10'), 5)))
Out[11]: 252

In [12]: len(list(subsets(symbols('x:20'), 10)))
Out[12]: 184756
```
Since `solve_poly_system` is an expensive function (it computes a Groebner basis!) we really don't want to call it many times like this: even just calling it three times is too many.

Actually what is needed here is to compute the Groebner basis of the system exactly once and then to infer from the basis which symbols can be solved. This is done by working backwards from the final polynomial looking for the symbols in reverse order:
```python
In [13]: gb = groebner([x**2 - y + z, x**2 - z**2], [x, y, z])

In [14]: gb
Out[14]: 
             ⎛⎡ 2    2       2    ⎤                              ⎞
GroebnerBasis⎝⎣x  - z , y - z  - z⎦, x, y, z, domain=ℤ, order=lex⎠

In [15]: for p in gb: print(p)
x**2 - z**2
y - z**2 - z
```
Here the last equation is `y - z**2 - z` and the last symbol is `z`. Since the equation contains `y` which is not the symbol we are looking for we can conclude that `z` is unspecified. We skip `z` and look instead for `y`. Since no symbol preceding `y` in the symbol ordering is in the equation we conclude that this equation gives us `y` in terms of later symbols and we have the equations:
```python
z = unspecified
y = z**2 + z
```
Now having found `z` and `y` and having used the final equation we look at the preceding equation and this time we are looking for `x` which we find is given in terms of `z`. We conclude then that the system is:
```
z = unspecified
y = z**2 + z
x**2 = z**2
```
Therefore the symbols that we can solve for are `y` and `x` in terms of `z`. We can use `solve_poly_system` to solve this but if we have already computed a Groebner basis then we should pass that basis in rather than having `solve_poly_system` recompute it.

Note that the reduced Groebner basis is a direct generalisation of the the RREF for a system of linear equations. The approach I am describing is a direct generalisation of the back-substitution stage in solving a system of linear equations after row-reduction where in the underdetermined case some symbols (columns) will be lacking pivots and are therefore considered free variables. The chief difference in the polynomial case is that we need all of the polynomials to be irreducible (need to factorise everything) and we need to handle leading coefficients for each symbol carefully e.g. if an equation was something like `z*x = 1` and we are looking for `x` then we need `z` to be nonzero (not that `solve` really handles this sort of thing).

Applying this approach to the example system from the bug report we have:
```python
In [18]: gb = groebner([x**2, x], [x, y, z])

In [19]: for p in gb: print(p)
x
```
We take the final (only) equation which is just `x=0` and we look among the ordered symbols `[x, y, z]` for the earliest symbol which is present in the equation which is `x`. Since this skips `z` and `y` both `z` and `y` are unspecified and our system is just `x=0` which gives `x` in terms of `y` and `z`.

I think that it would be worth making these changes in `solve_poly_system` itself or by having a new function that can sit alongside `solve_poly_system`.

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/issues/27003#issuecomment-2312140399_
            
