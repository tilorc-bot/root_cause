# 23637: Missing solutions from polynomial system (various solvers)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23637](https://github.com/sympy/sympy/issues/23637) |
| **State** | open |
| **Labels** | `polys`, `solvers`, `solvers.nonlinsolve`, `solvers.solve`, `solvers.solveset` |
| **Opened** | 2022-06-17 |
| **Updated** | 2023-02-19 |

## Body

This is from SO:
https://stackoverflow.com/questions/72620435/complete-solutions-of-system-of-equations-with-python/72635743?noredirect=1#comment128326052_72635743

The following system of polynomial equations is apparently one that SymPy's various solvers struggle with:
```python
from sympy import *
x,y = symbols('x,y')
rea1 = (1.0*10**(-4)*(x+2)*(4*y+3*x+1)**3) - 1.3 * ((-2*y-x+1)*(-y-x+1)*(2*y+2*x+6)**2)
rea2 = (1.0*10**(-4)*(y+1)*(4*y+3*x+1)**4) - 2.99 * ((-2*y-x+1)**2*(-y-x+1)*(2*y+2*x+6)**2)
```
The full set of approximate solutions for this system is:
```python
[x=-11,y=8],
[x=-3,y=2],
[x=5,y=-4],
[x=-2,y=-1],
[x=1.3236,y=-0.3242],
[x=-2.0091,y=-0.98836],
[x=-3.8143,y=0.84582],
[x=3.004,y=-1.0016],
[x=-4.0297,y=0.9959],
[x=-8.4744,y=9.4724]]
```
Various solvers depend on `solve_poly_system` which doesn't handle RootOf leading to the failure here. Also none of the solvers seems to know how to use Groebner bases to express the solutions to a system of polynomial equations using RootOf as I demonstrate below - the key is to obtain a separated Groebner basis. Also trying this system with various solvers has exposed some other bugs.

Using `solve` with `rational=False` immediately fails:
```python
n [13]: solve([rea1, rea2], [x, y], rational=False)
Out[13]: []
```
The various floats don't help but even converting to rational doesn't fix the problem:
```python
In [7]: eq1 = nsimplify(rea1)

In [8]: eq2 = nsimplify(rea2)

In [9]: eq1
Out[9]: 
                                                                                2
⎛  x      1  ⎞                3   13⋅(-x - 2⋅y + 1)⋅(-x - y + 1)⋅(2⋅x + 2⋅y + 6) 
⎜───── + ────⎟⋅(3⋅x + 4⋅y + 1)  - ───────────────────────────────────────────────
⎝10000   5000⎠                                           10                      

In [10]: eq2
Out[10]: 
                                                     2                             2
⎛  y       1  ⎞                4   299⋅(-x - 2⋅y + 1) ⋅(-x - y + 1)⋅(2⋅x + 2⋅y + 6) 
⎜───── + ─────⎟⋅(3⋅x + 4⋅y + 1)  - ─────────────────────────────────────────────────
⎝10000   10000⎠  
```
Using `solve` or `solve_poly_system` we don't get all of the solutions:
```python
In [11]: solve([eq1, eq2], [x, y])
Out[11]: [(-11, 8), (-3, 2), (-2, -1), (5, -4)]

In [15]: solve_poly_system([eq1, eq2], [x, y])
Out[15]: [(-11, 8), (-3, 2), (-2, -1), (5, -4)]
```
Using `nonlinsolve` with floats we get:
```python
In [2]: nonlinsolve([rea1, rea2], [x, y])
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-2-23d7a43d7e0e> in <module>
----> 1 nonlinsolve([rea1, rea2], [x, y])

~/current/sympy/sympy.git/sympy/solvers/solveset.py in nonlinsolve(system, *symbols)
   3780 
   3781     if polys:
-> 3782         poly_sol, poly_eqs = _handle_poly(polys, symbols)
   3783         if poly_sol and poly_sol[0]:
   3784             poly_syms = set().union(*(eq.free_symbols for eq in polys))

~/current/sympy/sympy.git/sympy/solvers/solveset.py in _handle_poly(polys, symbols)
   3569             # succeeded in finding all solutions. Return the solutions and also
   3570             # an empty list of remaining equations to be solved.
-> 3571             poly_sol = [dict(zip(symbols, res)) for res in result]
   3572             poly_eqs = no_equations
   3573 

TypeError: 'NoneType' object is not iterable
```
Most likely that is related to this:
```python
In [10]: print(solve_poly_system([rea1, rea2], [x, y], strict=True))
None
```
(With `strict=True` this should raise an error rather than return `None`.)

Using `nonlinsolve` with rationals this seems to consume all of the memory in my system:
```python
In [12]: nonlinsolve([eq1, eq2], [x, y]) # WARNING: this will bork your computer. Save your work first!
^C^C^C^C^C^C^C^C---------------------------------------------------------------------------
KeyboardInterrupt 
```
I

It seems that `nonlinsolve` calls `solveset` which calls `roots` to try and find the roots of this polynomial:
```python
266914265185269393688669336324770479948510404740998317410730365838373206755064230700728416215056386622977543084636470756579993594835985920468654633702893814784000000*_R**2 - 533828530370538787377338672649540959897020809481996634821460731676746413510128461401456832430112773245955086169272941513159987189671971840937309267405787629568000000*_R - 4003713977779040905330040044871557199227656071114974761160955487575598101325963460510926243225845799344663146269547061348699903922539788807029819505543407221760000000
```
Then `preprocess_roots` calls `_integer_basis` which asks for the divisors of:
```python
266914265185269393688669336324770479948510404740998317410730365838373206755064230700728416215056386622977543084636470756579993594835985920468654633702893814784000000
```
You can see from the factorisation that there will be a large number of `divisors` clearly we should not try to compute them:
```python
In [17]: factorint(2669142651852693936886693363247704799485104047409983174107303658383732067550642307
    ...: 00728416215056386622977543084636470756579993594835985920468654633702893814784000000)
Out[17]: 
{2: 16, 3: 23, 5: 6, 11: 9, 13: 2, 17: 4, 23: 3, 31: 4, 199: 1, 569: 4, 787: 4, 863: 4, 1163: 1, 21
43: 4, 9437: 4, 64467647: 1, 2086025603: 3, 14651663441047: 1}

In [25]: prod(_.values())
Out[25]: 5860491264
```
This call to `divisors` should be changed somehow:
https://github.com/sympy/sympy/blob/eb3ff31533b99cf1ea5e91736cd542f80a519dfb/sympy/polys/polyroots.py#L709
It would be more efficient to work with the prime factors rather than loop over all divisors but even then factorising large integers can be very expensive so really this shouldn't be doing that at all.

The problem with `solve` and `solve_poly_system` is different. It seems that `solve_poly_system` gives up if it can't express all roots in radicals even though they could be found using `RootOf`. The new `strict=True` flag can be used to see this:
```python
In [18]: solve_poly_system([eq1, eq2], [x, y], strict=True)
---------------------------------------------------------------------------
UnsolvableFactorError
```
So by default both `solve` and `solve_poly_system` are prepared to return only a subset of the possible solutions.

The way to find the complete solutions of a zero-dimensional system like this is as follows:
```python
In [34]: gb = groebner([eq1, eq2], [x, y]) # compute a simple lex groebner basis

In [35]: for p in gb: print(p.n(2), '\n')
x**2 + 2.0*x*y + 6.0*x - 0.0032*y**17 + 0.12*y**16 - 1.5*y**15 + 5.4*y**14 + 46.0*y**13 - 4.2e+2*y**12 + 2.8e+2*y**11 + 7.1e+3*y**10 - 1.9e+4*y**9 - 2.8e+4*y**8 + 1.7e+5*y**7 - 1.4e+5*y**6 - 2.4e+5*y**5 + 3.6e+5*y**4 + 5.4e+4*y**3 - 2.4e+5*y**2 + 3.6e+4*y + 3.4e+4 

x*y**2 - 16.0*x*y + 64.0*x - 0.051*y**17 + 1.9*y**16 - 24.0*y**15 + 87.0*y**14 + 7.5e+2*y**13 - 6.8e+3*y**12 + 4.5e+3*y**11 + 1.2e+5*y**10 - 3.1e+5*y**9 - 4.5e+5*y**8 + 2.7e+6*y**7 - 2.2e+6*y**6 - 3.9e+6*y**5 + 5.9e+6*y**4 + 8.8e+5*y**3 - 3.9e+6*y**2 + 5.8e+5*y + 5.5e+5 

y**18 - 36.0*y**17 + 4.4e+2*y**16 - 1.2e+3*y**15 - 1.6e+4*y**14 + 1.2e+5*y**13 + 4.5e+4*y**12 - 2.3e+6*y**11 + 3.9e+6*y**10 + 1.5e+7*y**9 - 4.4e+7*y**8 - 1.0e+7*y**7 + 1.2e+8*y**6 - 3.9e+7*y**5 - 1.3e+8*y**4 + 5.8e+7*y**3 + 6.4e+7*y**2 - 2.2e+7*y - 1.1e+7 
```
We can see here that the Groebner basis has not "separated". The final polynomial is univariate in `y` but we have then two polynomials involving both `x` and `y` and neither gives `x` linearly in terms of `y`. We can separate these by introducing a separating variable. However we need to first split this system into factors:
```python
In [37]: print(factor(gb[-1]))
(y - 8)**4*(y - 2)**4*(y + 1)*(y + 4)**3*(1486458984448*y**6 - 13378130860032*y**5 - 9304663749248*y**4 + 24026174913440*y**3 + 11603340642425*y**2 - 10668641006500*y - 3806451279900)/1486458984448
```
This gives 5 factors each of which can be used to make a simpler Groebner basis. In fact the linear factors just give the solution straight away:
```python
In [40]: c, fs = factor_list(gb[-1])

In [41]: factors = [f[0] for f in fs] # there should be a factors function for doing this...

In [42]: for f in factors: print(f)
y + 1
y + 4
y - 8
y - 2
1486458984448*y**6 - 13378130860032*y**5 - 9304663749248*y**4 + 24026174913440*y**3 + 11603340642425*y**2 - 10668641006500*y - 3806451279900

In [43]: groebner([eq1, eq2, factors[0]]) # linear factor
Out[43]: GroebnerBasis([x + 2, y + 1], x, y, domain=ℚ, order=lex)
```
Now the final factor isn't solvable by `roots`. We can still use it to make a simpler Groebner basis that is separated though:
```python
In [45]: gb2 = groebner([eq1, eq2, factors[-1]])

In [46]: for p in gb2: print(p.n(2), '\n')
x + 15.0*y**5 - 1.5e+2*y**4 + 53.0*y**3 + 1.9e+2*y**2 - 64.0*y - 39.0 

y**6 - 9.0*y**5 - 6.3*y**4 + 16.0*y**3 + 7.8*y**2 - 7.2*y - 2.6 
```
We can see here that finding the roots for `y` as RootOf will immediately give us the corresponding `x` values because the first polynomial is linear in `x`. The solutions therefore are:
```python
In [54]: yvals = Poly(gb2[1]).all_roots()

In [55]: [[xsol]] = linsolve([gb2[0]], [x])

In [56]: sols = [(xsol.subs(y, yval), yval) for yval in yvals]
```
It's a bit hard to see these expressions because of all the rootofs so I'll just show what they look like numerically as a Matrix:
```python
In [59]: Matrix(sols).evalf(10)
Out[59]: 
⎡3.004015936   -1.001592479 ⎤
⎢                           ⎥
⎢-2.009116351  -0.9883594794⎥
⎢                           ⎥
⎢1.323584948   -0.3241950484⎥
⎢                           ⎥
⎢-3.814341662  0.8458164195 ⎥
⎢                           ⎥
⎢-4.029708022  0.9959043702 ⎥
⎢                           ⎥
⎣-8.474434849   9.472426217 ⎦
```
(Really in this sort of situation it would be better to be able to just do `N(sols)` but that doesn't work.)

It's also possible to use `real_roots` in the above to find only the real solutions of the system (although in this case they are all real). It should be always possible using RootOf like this to find all solutions to any zero-dimensional polynomial system having all rational coefficients (although in some cases a separating variable is needed). We can return those solutions either as approximate floats or as potentially complicated exact expressions involving RootOf.

This polynomial system should not be hard to fully solve and demonstrates clear weaknesses in all the solvers. I think that perhaps the problem is the failure to factorise the Groebner basis. Some solvers can succeed in finding solutions if given the factored Groebner basis:
```python
In [23]: nonlinsolve(list([p.n() for p in gb2]), [x, y])
Out[23]: 
{(-8.47443484794348, 9.47242621738025), (-4.02970802196473, 0.995904370231476), (-3.81434166231525,
 0.845816419487189), (-2.00911635097176, -0.988359479355376), (1.32358494772284, -0.32419504840344)
, (3.00401593632583, -1.0015924793401)}
```
