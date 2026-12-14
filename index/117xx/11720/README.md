# 11720: Missing solutions or ZeroDivisionError in solve() with a system of polynomial equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11720](https://github.com/sympy/sympy/issues/11720) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2016-10-14 |
| **Updated** | 2019-03-13 |

## Body

Tested with Sympy version 1.0.

Consider these two slightly different systems of polynomial equations:

``` py
import sympy
c,x,y,z = sympy.var('c x y z', real=True)
k = sympy.var('k', real=True)
S1 = [c*x, c*y + k*(k*y + z), c*z + k*y, x**2+y**2+z**2-1]
S2 = [c*x, c*y + k*(y + z), c*z + k*(y + z) - z, x**2+y**2+z**2-1]
```

If you change k to be a specific positive value such as 1, both systems have 6 distinct solutions as expected:

``` py
>>> len(sympy.solve(S1, (c,x,y,z)))
6
>>> len(sympy.solve(S2, (c,x,y,z)))
6
```

But when k is a symbolic variable (or a symbolic constant such as pi), solve fails:

```
>>> sympy.solve(S1, (c,x,y,z)) # fails: 2 solutions only
[(0, -1, 0, 0), (0, 1, 0, 0)]

>>> sympy.solve(S2, (c,x,y,z))
ZeroDivisionError                         Traceback (most recent call last)
----> 1 sympy.solve(S2, (c,x,y,z))

sympy/solvers/solvers.py in solve(f, *symbols, **flags)
   1053         solution = _solve(f[0], *symbols, **flags)
   1054     else:
-> 1055         solution = _solve_system(f, symbols, **flags)
   1056 
   1057     #

sympy/solvers/solvers.py in _solve_system(exprs, symbols, **flags)
   1727             else:
   1728                 try:
-> 1729                     result = solve_poly_system(polys, *symbols)
   1730                     solved_syms = symbols
   1731                 except NotImplementedError:

sympy/solvers/polysys.py in solve_poly_system(seq, *gens, **args)
     47                 pass
     48 
---> 49     return solve_generic(polys, opt)
     50 
     51 

sympy/solvers/polysys.py in solve_generic(polys, opt)
    226 
    227     try:
--> 228         result = _solve_reduced_system(polys, opt.gens, entry=True)
    229     except CoercionFailed:
    230         raise NotImplementedError

sympy/solvers/polysys.py in _solve_reduced_system(system, gens, entry)
    220                     new_system.append(eq)
    221 
--> 222             for solution in _solve_reduced_system(new_system, new_gens):
    223                 solutions.append(solution + (zero,))
    224 

sympy/solvers/polysys.py in _solve_reduced_system(system, gens, entry)
    182             return [ (zero,) for zero in zeros ]
    183 
--> 184         basis = groebner(system, gens, polys=True)
    185 
    186         if len(basis) == 1 and basis[0].is_ground:

sympy/polys/polytools.py in groebner(F, *gens, **args)
   6481 
   6482     """
-> 6483     return GroebnerBasis(F, *gens, **args)
   6484 
   6485 

sympy/polys/polytools.py in __new__(cls, F, *gens, **args)
   6521             polys[i] = ring.from_dict(poly.rep.to_dict())
   6522 
-> 6523         G = _groebner(polys, ring, method=opt.method)
   6524         G = [Poly._from_dict(g, opt) for g in G]
   6525 

sympy/polys/groebnertools.py in groebner(seq, ring, method)
     43             seq = [ s.set_ring(ring) for s in seq ]
     44 
---> 45     G = _groebner(seq, ring)
     46 
     47     if orig is not None:

sympy/polys/groebnertools.py in _buchberger(f, ring)
    236         # ordering divisors is on average more efficient [Cox] page 111
    237         G1 = sorted(G, key=lambda g: order(f[g].LM))
--> 238         ht = normal(h, G1)
    239 
    240         if ht:

sympy/polys/groebnertools.py in normal(g, J)
    107             return None
    108         else:
--> 109             h = h.monic()
    110 
    111             if not h in I:

sympy/polys/rings.py in monic(f)
   1919             return f
   1920         else:
-> 1921             return f.quo_ground(f.LC)
   1922 
   1923     def mul_ground(f, x):

sympy/polys/rings.py in quo_ground(f, x)
   1949 
   1950         if not x:
-> 1951             raise ZeroDivisionError('polynomial division')
   1952         if not f or x == domain.one:
   1953             return f

ZeroDivisionError: polynomial division
```

Replacing the constraint `c*x` with just `x` removes the two solutions where `c==0`: in that case, `solve` works fine for both systems, returning the expected 4 solutions even when `k` is symbolic.

