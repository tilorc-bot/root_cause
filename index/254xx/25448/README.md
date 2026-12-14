# 25448: Use `DomainMatrix` to speed up `Matrix` inverse

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25448](https://github.com/sympy/sympy/issues/25448) |
| **State** | open |
| **Labels** | `Performance`, `domainmatrix`, `matrices` |
| **Opened** | 2023-07-30 |
| **Updated** | 2023-12-04 |

## Body

This issue is to discuss speeding Matrix.inv for matrices with different kinds of expressions. Here is an example of why we might want to do that:
```python
In [12]: M = randMatrix(5) + randMatrix(5)*x

In [13]: M
Out[13]: 
⎡29⋅x + 99  65⋅x + 67  40⋅x + 83  64⋅x + 91  51⋅x + 90⎤
⎢                                                     ⎥
⎢20⋅x + 27  78⋅x + 65  85⋅x + 86  3⋅x + 92   88⋅x + 41⎥
⎢                                                     ⎥
⎢71⋅x + 91  86⋅x + 83  49⋅x + 49     85      3⋅x + 88 ⎥
⎢                                                     ⎥
⎢6⋅x + 26   7⋅x + 66   10⋅x + 96  13⋅x + 81  6⋅x + 47 ⎥
⎢                                                     ⎥
⎣10⋅x + 10  43⋅x + 31  8⋅x + 19   73⋅x + 99  53⋅x + 20⎦

In [14]: %time M1 = M.inv()
CPU times: user 19.4 s, sys: 10.7 ms, total: 19.4 s
Wall time: 19.4 s

In [15]: %time M2 = M.to_DM().to_field().inv().to_Matrix()
CPU times: user 131 ms, sys: 0 ns, total: 131 ms
Wall time: 130 ms

In [16]: M1 == M2
Out[16]: True
```
This is pretty much the simplest case for a "symbolic" matrix: linear expressions involving a single symbol and already `Matrix.inv` is slow for a dense 5x5 matrix. We can see that in this case the `DomainMatrix.inv()` method computes the exact same result as the `Matrix.inv()` method but does so about 150x faster so it would seem like a no-brainer to use it instead. Actually this is not even the fastest method because fraction free methods are faster:
```python
In [21]: %time Mi, den = M.to_DM().inv_den()
CPU times: user 26.6 ms, sys: 35 µs, total: 26.6 ms
Wall time: 25.7 ms

In [22]: %time M3 = (Mi.to_field() / den).to_Matrix()
CPU times: user 23.3 ms, sys: 0 ns, total: 23.3 ms
Wall time: 22.3 ms

In [23]: %time M4 = Mi.to_Matrix() / den.as_expr()
CPU times: user 6.88 ms, sys: 0 ns, total: 6.88 ms
Wall time: 6.62 ms

In [24]: M1 == M2 == M3 == M4
Out[24]: True
```
While `Matrix.inv` (`M1`) takes 20 seconds we see that `DomainMatrix.inv` (`M2`) takes 130 milliseconds but here we have two fraction-free approaches `M3` and `M4` which take either 50 milliseconds (26+22) or 30 milliseconds (26+6). In this case the different methods all give the same output and the fastest (`M4`) is about 600x faster than the current `Matrix.inv()` method. It is important to note here that for these kinds of polynomial expressions in the matrix we are guaranteed to have that `M1 == M2 == M3` exactly but `M4` might have uncancelled expressions because the division is performed with `Expr` rather than in a domain. The critical choice most of the time is whether to use `M3` which is the fastest method that gives simpler results or `M4` which is fastest by avoiding the gcd cost from cancellation. A third option is to have a fully division-free (rather than fraction-free) approach and the `DomainMatrix.adj_det` method can do exactly that although it is possibly faster to adapt `inv_den` (`rref_den`) to support not dividing at all.

Issue gh-25410 discusses speeding up Matrix by having it use DomainMatrix in the case that the matrix consists only of rational numbers or integers. That case is the easiest case because:

1. A Matrix already has an internal DomainMatrix that is already in the ZZ, QQ or EXRAW domain so we typically already have a DomainMatrix in a suitable domain for the operation so constructing a domain and converting to the domain is usually trivial.
2. There are relatively few parameters to consider when thinking about different algorithms.
3. The outputs are unambiguous because there is only one representation for integers or rational numbers in SymPy (excluding unevaluated expressions).

The case of matrices with more general classes of expressions is significantly more complicated:

1. Expressions can have expanded and unexpanded forms e.g. `(x + 1)**2` vs `x**2 + 2*x + 1` so the exact form of output is not pre-defined.
2. Just identifying and constructing a domain and then converting to that domain can be expensive in some cases e.g. because it causes the expansion of all powers.
3. The number of parameters to consider when choosing algorithms is much greater (e.g. how many terms do we have? how many symbols do we have? what are the degree of any polynomials? etc).

The PR gh-25443 makes RREF faster for ZZ and QQ which speeds up computing inverses of matrices of integers or rationals significantly. In the case of matrix inverse for more complicated domains that approach does not help because it is a bad idea to use `rref` at all in those cases: instead `rref_den` should be used for fraction-free elimination.

The lucky thing for us right now is that compared to the current (default) matrix inverse method we can answer all of these questions by saying that it would always be better to convert to a DomainMatrix using the default options of `construct_domain` and then use `DomainMatrix` to compute the result if a suitable (not `EX`) domain is found. The reasons we might sometimes *not* want to convert a matrix to `DomainMatrix` are to avoid expanding powers or to avoid costly gcd conversions (although we can avoid the gcd like `M4` does above). The default `Matrix.inv` method always expands all powers and cancels the ratio with the determinant exactly like `DomainMatrix` would except that it does so much slower using `Expr` rather than doing it efficiently with a domain. We can this with e.g.:
```
In [19]: M = Matrix([[(1+x)**2]])

In [20]: M
Out[20]: 
⎡       2⎤
⎣(x + 1) ⎦

In [21]: M.inv()  # expands powers
Out[21]: 
⎡     1      ⎤
⎢────────────⎥
⎢ 2          ⎥
⎣x  + 2⋅x + 1⎦

In [22]: M = Matrix([[(x**2 - 1)/(x - 1)]])

In [23]: M
Out[23]: 
⎡ 2    ⎤
⎢x  - 1⎥
⎢──────⎥
⎣x - 1 ⎦

In [24]: M.inv()  # cancels polynomials
Out[24]: 
⎡  1  ⎤
⎢─────⎥
⎣x + 1⎦
```
So even for a 1x1 matrix the default matrix inverse method always expands all powers and cancels denominators. Note that there are good reasons for doing this most of the time but it just does not always give the best representation e.g. if you happen to have a large unexpanded power like `(x + 1)**1000` and also the gcd cancellation is potentially slow and does not always improve the output. So there can be reasons for wanting expansion and cancellation and there can also be reasons for not wanting them. Since `Matrix.inv` already does these things though we will not cause any (new) problems by doing the same but more efficiently with `DomainMatrix`.

Another reason for not converting to a domain would be that constructing an algebraic field can be expensive (gh-22848) however this is an option that is enabled by default with `construct_domain`. For simple algebraic fields DomainMatrix is much faster but in complex cases just constructing the domain using `primitive_element` is slower than any of the linear algebra itself. Conservatively we should *not* use `extension=True` when converting to a `DomainMatrix` to avoid this potentially expensive operation.

The `Matrix.inv` method has a number of `method=` options that return different results computed in different ways. The default method is `GE` which is what I am comparing with above which is basically just a slow version of what `DomainMatrix.inv` does over a field so we can change that default to use `DomainMatrix` making it a lot faster.

The other `Matrix.inv` methods return different results possibly without expansion or cancellation e.g.:
```python
In [29]: M = Matrix([[(1+x)**2]])

In [30]: M.inv('ADJ')
Out[30]: 
⎡   1    ⎤
⎢────────⎥
⎢       2⎥
⎣(x + 1) ⎦
```
Since these other methods do not expand powers or do cancellation none of them is equivalent to what DomainMatrix does but importantly none of them is the method that is used by default. There are both advantages and disadvantages in not expanding powers so I propose to leave each of those methods as they are. Those other methods can be faster in some cases or in certain cases might produce simpler results. Internally they all use `.equals(0)` which uses `simplify` and so they can also be extremely slow and can fail to detect some non-invertible matrices (although they would probably be able to detect non-invertible matrices in most situations where `DomainMatrix` would have a suitable domain).

Here are some timings that compare DomainMatrix.inv() with Matrix.inv():
```python
In [63]: def inv_DM(M):
    ...:     dM = M.to_DM()
    ...:     dMi, den = dM.inv_den()
    ...:     return (dMi.to_field() / den).to_Matrix()
    ...: 

In [64]: def inv_DM_no_cancel(M):
    ...:     dM = M.to_DM()
    ...:     dMi, den = dM.inv_den()
    ...:     return dMi.to_Matrix() / dM.domain.to_sympy(den)
    ...: 
```
Timings for Matrix:
```python
In [67]: for n in [1,2,3,4,5]:
    ...:     M = randMatrix(n) + randMatrix(n)*x
    ...:     print(f'Time to invert a {n} by {n} matrix:')
    ...:     %time ok = M.inv()
    ...: 
Time to invert a 1 by 1 matrix:
CPU times: user 77.5 ms, sys: 33 µs, total: 77.5 ms
Wall time: 76.6 ms
Time to invert a 2 by 2 matrix:
CPU times: user 236 ms, sys: 0 ns, total: 236 ms
Wall time: 236 ms
Time to invert a 3 by 3 matrix:
CPU times: user 855 ms, sys: 0 ns, total: 855 ms
Wall time: 855 ms
Time to invert a 4 by 4 matrix:
CPU times: user 4.36 s, sys: 0 ns, total: 4.36 s
Wall time: 4.36 s
Time to invert a 5 by 5 matrix:
CPU times: user 21.6 s, sys: 843 µs, total: 21.6 s
Wall time: 21.6 s
```
It is worth noting that this particular problem will scale badly under any implementation just because computing the inverse of arbitrary symbolic matrices generally scales badly. The scaling of Matrix.inv though is very bad here: it looks like inverting a `n x n` matrix is exponential like `O(4^n)`.

Here are timings for DomainMatrix with cancellation but not that I'm increasing the size of the matrices exponentially rather than linearly:
```python
In [73]: for n in [1,2,4,8,16,32,64]:
    ...:     M = randMatrix(n) + randMatrix(n)*x
    ...:     print(f'Time to invert a {n} by {n} matrix:')
    ...:     %time ok = inv_DM(M)
    ...: 
Time to invert a 1 by 1 matrix:
CPU times: user 31.5 ms, sys: 4 ms, total: 35.5 ms
Wall time: 35.1 ms
Time to invert a 2 by 2 matrix:
CPU times: user 19.9 ms, sys: 0 ns, total: 19.9 ms
Wall time: 19.3 ms
Time to invert a 4 by 4 matrix:
CPU times: user 37.1 ms, sys: 0 ns, total: 37.1 ms
Wall time: 36.5 ms
Time to invert a 8 by 8 matrix:
CPU times: user 218 ms, sys: 0 ns, total: 218 ms
Wall time: 218 ms
Time to invert a 16 by 16 matrix:
CPU times: user 2.53 s, sys: 0 ns, total: 2.53 s
Wall time: 2.53 s
Time to invert a 32 by 32 matrix:
CPU times: user 37 s, sys: 19 ms, total: 37 s
Wall time: 37 s
Time to invert a 64 by 64 matrix:
^C---------------------------------------------------------------------------
KeyboardInterrupt
```
This is much faster and looks more like `O(n^4)` which is a lot better than `O(4^n)`. Computing the inverse requires `n^3` operations but those operations will end up being with polynomials of degree `n`. At larger sizes things like the bit count of the coefficients would come into play and eventually the limiting factor would be that SymPy does not have asymptotically fast polynomial multiplication (if we used `flint`' polynomials then all this would be faster).

Without cancellation (`inv_DM_no_cancel`) the equivalent timings are similar. That is because cancellation is not the dominant cost for this domain (`ZZ[x]`). Cancellation can be much more expensive for some other domains though.

If `Matrix.inv` takes 20 seconds to invert a 5x5 matrix then scaling up like `4^n` suggests it would take 10 billion years to invert a 32x32 matrix which is approximately the age of the known universe. Instead DomainMatrix can do it in about 37 seconds so I propose that we use `DomainMatrix` as the default method for computing `Matrix.inv` whenever `construct_domain` gives a non EX-domain (e.g. `ZZ_I`, `QQ_I`, `ZZ[x]`, `ZZ(x)`, `ZZ[x, y]` etc.). A bit
of work would be needed to handle simple algebraic extensions like `Q(sqrt(2))` without incurring the extreme costs of `primitive_element` in more complex cases. A bit more work would be needed to make a domain that can handle many algebraic elements (e.g. gh-22852). A bit more work would be needed to handle things like `sin` and `cos` that are transcendental but algebraically dependent.

Another possibility I have considered is using `parallel_poly_from_expr` instead of `construct_domain` because it is a bit greedier. We can use this to detect cases where we might want to construct an algebraic extension field e.g.:
```python
In [79]: parallel_poly_from_expr([x**2, sqrt(2), exp(x)])
Out[79]: 
([Poly(x**2, x, exp(x), sqrt(2), domain='ZZ'),
  Poly((sqrt(2)), x, exp(x), sqrt(2), domain='ZZ'),
  Poly((exp(x)), x, exp(x), sqrt(2), domain='ZZ')],
 {'gens': (x, exp(x), sqrt(2)), 'domain': ZZ, 'polys': False})

In [80]: construct_domain([x**2, sqrt(2), exp(x)])  # useless
Out[80]: (EX, [EX(x**2), EX(sqrt(2)), EX(exp(x))])
```
We would then need to inspect the generators to see what we want to do with them. For example with a single algebraic generator like `sqrt(2)` we definitely want to use an extension field like `QQ.algebraic_field(sqrt(2))`. Likewise we can decide if we want to treat `x` and `exp(x)` as being algebraically independent while at the same time rejecting dependent generators like `sin(x)` and `cos(x)`. For the example we could choose a domain like `QQ(sqrt(2))[x, exp(x)]`. A downside of `parallel_poly_from_expr` is that it only works for polynomials and not rational functions but we can just use `as_numer_denom` first (like e.g. `apart` does - maybe there should be a general function for this).
