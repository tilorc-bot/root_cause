# 11240: Polynomial division over ZZ[x]

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11240](https://github.com/sympy/sympy/issues/11240) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2016-06-14 |
| **Updated** | 2019-03-16 |

## Body

 I was about to write division for polynomials for SymEngine. I am confused about some results. I want to division of polynomials in the integer ring, and restrict the results to the integer ring. Ofcourse, the integer ring is not euclidean, so there is no universal way to define euclidean division.

```
In [14]: q = Poly(2*x)
In [15]: p = Poly(5*x**2)
In [16]: div(p, q, domain=ZZ)
Out[16]: (Poly(0, x, domain='ZZ'), Poly(5*x**2, x, domain='ZZ'))
```

I tested the same on other popular libraries like Flint and Sage. Both give this output : 

```
Out[16]: (Poly(2*x, x, domain='ZZ'), Poly(x**2, x, domain='ZZ'))
```

So, sympy says `5x**2 = (0 * 2x) + 5x**2`, while the others `5x**2 = (2x * 2x) + x**2`

I had a brief discussion with @jksuom about this, and he said 

> The operation `quo_rem` is mathematically well defined only in so-called Euclidean domains. They are principal ideal domains (PIDs) equipped with a 'Euclidean function. `ZZ` is not a PID, so there is no universal agreement on how `quo_rem` should be defined. I think that there are some appealing features in the way it is defined in sage, but one cannot say that SymPy's way would be wrong, either.
> 
> It seems that the main (only?) practical use of `quo_rem` in non-Euclidean domains is for testing if an element is divisible by another. That happens when the remainder vanishes. Both ways of defining `quo_rem` in `ZZ` can be used to decide this.

Considering the only practical use of `quo_rem` is, testing divisibility, it does not make a difference. But the problem for SymEngine is that, we have two types of Polynomial classes `UIntPoly` (symengine's implementation) and `UIntPolyFlint` (the flint poly wrapper). When calling `quo_rem` on two (same) polys of both types, a user should get the same answer (and he would be expecting the same too). As a library I feel there must be this consistency.

ping @certik @isuruf @asmeurer @mattpap 

