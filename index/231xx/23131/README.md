# 23131: Improving sparse polynomial gcd

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23131](https://github.com/sympy/sympy/issues/23131) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2022-02-20 |
| **Updated** | 2026-03-17 |

## Body

This issue is to keep track of making improvements to gcd calculations with sparse polynomials. Currently sparse polynomial gcd is slow particularly when there are many generators. You can read more about sparse polynomials and how they are implemented in sympy here:
https://docs.sympy.org/latest/modules/polys/domainsintro.html

The slowness of polynomial gcd impacts on many other things:

1. DomainMatrix calculations like rref, det, inv etc.
2. Solvers such as linsolve, solve, etc
3. Integration routines (i.e. the heurisch integration method).
4. Simplification functions such as `cancel` and anything that uses that (e.g. the risch integration method).
4. Many more things

What this means is that improving the speed of polynomial gcd algorithms can make many parts of sympy much faster. In some cases gcd is not being directly used in sympy *because* it is slow but having faster gcd would make it possible to make more widespread use of gcd. For example the heurisch algorithm deliberately avoids using domain elements to avoid the cost of slow sparse gcd and instead pays a heavy performance penalty to switch back and forth between the domain element representation and the Expr representation:
https://github.com/sympy/sympy/blob/dfef951e777dba36ad75162c8dc9402b228d11ed/sympy/integrals/heurisch.py#L674-L681

Here is a simple example of something that is slow:
```python
In [23]: xs = symbols("x:100")

In [24]: K = ZZ.poly_ring(*xs)

In [25]: p1 = K.from_sympy(Add(*xs))

In [26]: p1
Out[26]: x0 + x1 + x2 + x3 + x4 + x5 + x6 + x7 + x8 + x9 + x10 + x11 + x12 + x13 + x14 + x15 + x16 + x17 + x18 + x19 + x20 + x21 + x22 + x23 + x24 + x25 + x26 + x27 + x28 + x29 + x30 + x31 + x32 + x33 + x34 + x35 + x36 + x37 + x38 + x39 + x40 + x41 + x42 + x43 + x44 + x45 + x46 + x47 + x48 + x49 + x50 + x51 + x52 + x53 + x54 + x55 + x56 + x57 + x58 + x59 + x60 + x61 + x62 + x63 + x64 + x65 + x66 + x67 + x68 + x69 + x70 + x71 + x72 + x73 + x74 + x75 + x76 + x77 + x78 + x79 + x80 + x81 + x82 + x83 + x84 + x85 + x86 + x87 + x88 + x89 + x90 + x91 + x92 + x93 + x94 + x95 + x96 + x97 + x98 + x99

In [27]: p2 = p1 ** 2

In [28]: %time ok = p1.gcd(p2)
CPU times: user 3.29 s, sys: 0 ns, total: 3.29 s
Wall time: 3.29 s
```
Profiling this case with cProfile (`%prun` magic in ipython/isympy) shows that the time is spent in the `heugcd` function:
```python
In [32]: %prun -s cumulative ok = p1.gcd(p2)

         1219102 function calls (1219003 primitive calls) in 2.731 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000    3.650    3.650 {built-in method builtins.exec}
        1    0.000    0.000    3.650    3.650 <string>:1(<module>)
        1    0.000    0.000    3.650    3.650 rings.py:2118(gcd)
        1    0.000    0.000    3.650    3.650 rings.py:2121(cofactors)
        1    0.000    0.000    3.526    3.526 rings.py:2166(_gcd)
        1    0.002    0.002    3.526    3.526 rings.py:2176(_gcd_ZZ)
    100/1    0.062    0.001    3.523    3.523 heuristicgcd.py:7(heugcd)
...
```
The heugcd algorithm is implemented in sympy here:
https://github.com/sympy/sympy/blob/dfef951e777dba36ad75162c8dc9402b228d11ed/sympy/polys/heuristicgcd.py#L7
The reference for the algorithm is Liao95 as listed here:
https://github.com/sympy/sympy/blob/master/doc/src/modules/polys/literature.rst
```
.. [Liao95] Hsin-Chao Liao,  R. Fateman, Evaluation of the heuristic
    polynomial GCD, International Symposium on Symbolic and Algebraic
    Computation (ISSAC), ACM Press, Montreal, Quebec, Canada, 1995,
    pp. 240--247
```
If you read that reference you can see that it compares HEUGCD to a number of other algorithms and there are clearly many cases where it is not the best choice of algorithm.

I think that most CAS will use a selection of different algorithms for handling different cases depending on e.g. the number of nonzero terms in the polynomial or the degree etc but most of the time "modular" algorithms will be used. You can read more extended discussions of different gcd algorithms in these textbook references:
```
Chapter 7 (this book is a bit out-dated now):
Algorithms for Computer Algebra 1992 by Geddes, Keith O., Czapor, Stephen R., Labahn, George

Chapter 6 of this book:
Von zur Gathen, J., & Gerhard, J. (2013). Modern Computer Algebra (3rd ed.). Cambridge: Cambridge University Press. doi:10.1017/CBO9781139856065

Chapter "Generalized Polynomial Remainder Sequences" in
Computer algebra symbolic and algebraic computation
B Buchberger, GE Collins, R Loos, R Albrecht
```
The current strategy used in sympy for gcd of sparse polynomials can be seen here:
https://github.com/sympy/sympy/blob/dfef951e777dba36ad75162c8dc9402b228d11ed/sympy/polys/rings.py#L2166-L2190
Quick summary:
1. If the domain of the polynomial coefficients is ZZ or QQ (integers or rational numbers) then use HEUGCD.
2. Otherwise use the dense implementation of the PRS algorithm.

There are two problems here:
1. HEUGCD is probably not the best algorithm even if the domain is ZZ.
2. The dense implementation of PRS is very inefficient if the polynomial ring has many generators.

As an example of point 2 we can use the `ZZ_I` (Gaussian integers) domain:
```python
In [18]: xs = symbols("x:50")

In [19]: K = ZZ_I.poly_ring(*xs)

In [20]: p1 = K.from_sympy(Add(*(xi * I ** ni for ni, xi in enumerate(xs))))

In [21]: p2 = p1 ** 2

In [22]: %time ok = p1.gcd(p2)
CPU times: user 8.51 s, sys: 0 ns, total: 8.51 s
Wall time: 8.51 s
```
It should be possible to compute this in much less time. Profiling we can see
```python
In [23]: %prun -s cumulative p1.gcd(p2)

         29228161 function calls (28103257 primitive calls) in 15.593 seconds

   Ordered by: cumulative time

   ncalls  tottime  percall  cumtime  percall filename:lineno(function)
        1    0.000    0.000   15.593   15.593 {built-in method builtins.exec}
        1    0.000    0.000   15.593   15.593 <string>:1(<module>)
        1    0.000    0.000   15.593   15.593 rings.py:2118(gcd)
        1    0.000    0.000   15.593   15.593 rings.py:2121(cofactors)
        1    0.000    0.000   15.576   15.576 rings.py:2166(_gcd)
        1    0.001    0.001   15.576   15.576 compatibility.py:662(dmp_inner_gcd)
      4/1    0.000    0.000   15.205   15.205 euclidtools.py:1560(dmp_inner_gcd)
      4/1    0.000    0.000   14.910   14.910 euclidtools.py:1524(_dmp_inner_gcd)
      5/1    0.000    0.000   14.910   14.910 euclidtools.py:1037(dmp_rr_prs_gcd)
     1330    0.004    0.000   13.235    0.010 densearith.py:160(dmp_mul_term)
110678/1338    0.682    0.000   13.224    0.010 densearith.py:792(dmp_mul)
     1328    0.001    0.000   13.218    0.010 densearith.py:184(<listcomp>)
   134930    0.205    0.000    8.050    0.000 densearith.py:548(dmp_add)
        2    0.000    0.000    7.901    3.951 densearith.py:1653(dmp_quo)
        2    0.002    0.001    7.901    3.951 densearith.py:1608(dmp_div)
   1325/2    0.015    0.000    7.899    3.950 densearith.py:1357(dmp_rr_div)
   128559    0.246    0.000    7.263    0.000 decorators.py:224(_func)
        1    0.000    0.000    6.825    6.825 euclidtools.py:529(dmp_subresultants)
...
```
The calls to `dmp_*` functions show that the dense polynomial representation is being used but this representation is not efficient when there are many symbols. Instead the sparse representation should be used. To make the example more extreme we can use very simple polynomials:
```python
In [26]: p1 = K.from_sympy(xs[10] + xs[40])

In [27]: p1
Out[27]: x10 + x40

In [28]: p2 = p1 ** 2

In [29]: p2
Out[29]: x10**2 + (2 + 0*I)*x10*x40 + x40**2

In [30]: %time p1.gcd(p2)
CPU times: user 2.9 s, sys: 4 ms, total: 2.91 s
Wall time: 2.91 s
Out[30]: x10 + x40
```
Clearly it should not take 3 seconds to compute the gcd of these small polynomials. The reason it is so slow is because the dense representation needs to recurse through all generators in the polynomial ring even if they are not present in the polynomial in question. The sparse representation of this polynomial can be seen like this:
```python
In [33]: dict(Poly(xs[10] + xs[40], z).rep.rep[0])
Out[33]: {(1, 0): mpz(1), (0, 1): mpz(1)}
```
However the dense representation is
```python
In [35]: Poly(xs[10] + xs[40], xs).rep.rep
Out[35]: 
[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[mpz(1)]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]],
           [[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[mpz(1)]]]]]]]]],
                                         [[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]
```
Here the PRS algorithm needs to apply recursively for each nested list which is absurdly inefficient. In a sparse representation we would begin by checking which symbols are in the polynomial and only apply PRS for each of those.

It is probably possible to improve the dense representation for this kind of case but really it would be better to have a sparse implementation of the PRS algorithm. I have some basic code for this in #20874 that could maybe be improved and used for this case. You can also find many descriptions of and references for variants of the PRS algorithm in the textbooks referred to above. A more self-contained description can be found here:
```
W. S. Brown. 1978. The Subresultant PRS Algorithm. ACM Trans. Math. Softw. 4, 3 (Sept. 1978), 237–249. DOI:https://doi.org/10.1145/355791.355795
```
That paper also discusses the extremes of sparse vs dense in which the PRS algorithm might be better replaced by a determinant calculation.

Longer term I would like to leverage the power of the FLINT library for much of this. 
https://www.flintlib.org/
https://fredrikj.net/python-flint/
FLINT provides very fast routines for gcd of dense univariate or sparse multivariate polynomials over the integers or the rationals. That cannot fully replace having an implementation of these things in SymPy because more complicated domains need to be supported in SymPy. However any algorithms that can be reduced to the cases that FLINT can handle will be able to run enormously faster by using FLINT's optimised C routines. It's also worth checking out what strategies are used in FLINT e.g. for dense univariate polynomials with integer coefficients the strategy is:
https://github.com/wbhart/flint2/blob/trunk/fmpz_poly/gcd.c#L19-L44
For multivariate sparse polynomials with integer coefficients the strategy looks complicated and is given by this function:
https://github.com/wbhart/flint2/blob/a9c3f41a70aae7ae229e11286543ea139df8df3f/fmpz_mpoly_factor/gcd_algo.c#L1892
Apart from a bunch of quick checks for trivial cases it looks like the main logic is here:
https://github.com/wbhart/flint2/blob/a9c3f41a70aae7ae229e11286543ea139df8df3f/fmpz_mpoly_factor/gcd_algo.c#L1702-L1714
In other words the bma algorithm is tried and then Brown and then Zippel. The Zippel algorithm is a sparse modular algorithm described in this paper which also has references for information about the Brown algorithm (also sparse modular):
```
Zippel, Richard. "Probabilistic algorithms for sparse polynomials." International symposium on symbolic and algebraic manipulation. Springer, Berlin, Heidelberg, 1979.
```

The things that broadly need to be done to improve polynomial GCD are:

1. Implement some variant(s) of the PRS algorithm for the sparse polynomial representation.
2. Implement modular GCD algorithms.
3. Add benchmarks for polynomial gcd in different representations and domains and with different kinds of sparseness (the Liao paper above has some good examples).
4. Explore and benchmark when different algorithms or implementations are faster and implement logic for different strategies.
5. Improve the Python bindings for FLINT and make use of them in SymPy.
6. Make better use of the improved gcd calculations by changing the algorithms used for things like matrix inverse.

A GSOC project could focus on only a small part of the work described above and could still make an enormous difference to the overall speed of SymPy. The list of things above is too much for a single GSOC project though unless the candidate already has a lot of background knowledge in this area.

For example a project could focus on particular cases that are slow with e.g. computing the inverse of a matrix and then add a gcd algorithm that improves that particular case and then also work on improving the matrix inverse code to make use of it. Alternatively a project could focus on improving the speed of the symbolic integration code (specifically heurisch) and improving gcd to help with that case. Alternatively a GSOC project could be purely focused on improving gcd algorithms.

The simplest thing that would make the biggest difference right now would just be implementing the sparse PRS algorithm along with efficient handling of trivial gcd cases (e.g. polynomials that have no symbols in common). That, along with a good suite of benchmarks and maybe some improvements to something like the matrix inverse code would make a good project.
