# 20356: RootSet and .evalf for sets

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20356](https://github.com/sympy/sympy/issues/20356) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2020-10-29 |
| **Updated** | 2020-11-11 |

## Body

This is coming from a SO question:
https://stackoverflow.com/questions/64576993/sympy-solve-vs-solveset-vs-nsolve

Looking at this example raised a whole bunch of different issues so I'll just jot them all down here.

For the following equation `solveset` gives a correct result but it is not very usable:
```python
from sympy import pi, S, solve, solveset, nsolve, symbols

(n_go, P_l, T, gamma_w, P_g, r, R_mol) = symbols(
    'n_go, P_l, T, gamma_w, P_g, r, R_mol', real=True)

expr = -P_g + P_l - 3*R_mol*T*n_go/(4*r**3*pi) + 2*gamma_w/r
soln = solveset(expr, r, domain=S.Reals)
```
The output is
```
In [145]: repr(soln)                                                                                                                                          
Out[145]: 'Complement(Intersection(FiniteSet(-4*gamma_w**2/(3*(P_g - P_l)**2*(81*R_mol*T*n_go/(2*(4*pi*P_g - 4*pi*P_l)) - 8*gamma_w**3/(P_g - P_l)**3 + sqrt(-256*gamma_w**6/(P_g - P_l)**6 + (81*R_mol*T*n_go/(4*pi*P_g - 4*pi*P_l) - 16*gamma_w**3/(P_g - P_l)**3)**2)/2)**(1/3)) + 2*gamma_w/(3*(P_g - P_l)) - (81*R_mol*T*n_go/(2*(4*pi*P_g - 4*pi*P_l)) - 8*gamma_w**3/(P_g - P_l)**3 + sqrt(-256*gamma_w**6/(P_g - P_l)**6 + (81*R_mol*T*n_go/(4*pi*P_g - 4*pi*P_l) - 16*gamma_w**3/(P_g - P_l)**3)**2)/2)**(1/3)/3, -4*gamma_w**2/(3*(-1/2 - sqrt(3)*I/2)*(P_g - P_l)**2*(81*R_mol*T*n_go/(2*(4*pi*P_g - 4*pi*P_l)) - 8*gamma_w**3/(P_g - P_l)**3 + sqrt(-256*gamma_w**6/(P_g - P_l)**6 + (81*R_mol*T*n_go/(4*pi*P_g - 4*pi*P_l) - 16*gamma_w**3/(P_g - P_l)**3)**2)/2)**(1/3)) + 2*gamma_w/(3*(P_g - P_l)) - (-1/2 - sqrt(3)*I/2)*(81*R_mol*T*n_go/(2*(4*pi*P_g - 4*pi*P_l)) - 8*gamma_w**3/(P_g - P_l)**3 + sqrt(-256*gamma_w**6/(P_g - P_l)**6 + (81*R_mol*T*n_go/(4*pi*P_g - 4*pi*P_l) - 16*gamma_w**3/(P_g - P_l)**3)**2)/2)**(1/3)/3, -4*gamma_w**2/(3*(-1/2 + sqrt(3)*I/2)*(P_g - P_l)**2*(81*R_mol*T*n_go/(2*(4*pi*P_g - 4*pi*P_l)) - 8*gamma_w**3/(P_g - P_l)**3 + sqrt(-256*gamma_w**6/(P_g - P_l)**6 + (81*R_mol*T*n_go/(4*pi*P_g - 4*pi*P_l) - 16*gamma_w**3/(P_g - P_l)**3)**2)/2)**(1/3)) + 2*gamma_w/(3*(P_g - P_l)) - (-1/2 + sqrt(3)*I/2)*(81*R_mol*T*n_go/(2*(4*pi*P_g - 4*pi*P_l)) - 8*gamma_w**3/(P_g - P_l)**3 + sqrt(-256*gamma_w**6/(P_g - P_l)**6 + (81*R_mol*T*n_go/(4*pi*P_g - 4*pi*P_l) - 16*gamma_w**3/(P_g - P_l)**3)**2)/2)**(1/3)/3), Reals), FiniteSet(0))'
```
Essentially the equation is like a cubic:
```julia
In [146]: expr                                                                                                                                                
Out[146]: 
            3⋅Rₘₒₗ⋅T⋅n_go   2⋅γ_w
-P_g + Pₗ - ───────────── + ─────
                     3        r  
                4⋅π⋅r            

In [147]: expand(expr*r**3)                                                                                                                                   
Out[147]: 
       3       3   3⋅Rₘₒₗ⋅T⋅n_go          2
- P_g⋅r  + Pₗ⋅r  - ───────────── + 2⋅γ_w⋅r 
                        4⋅π    
```
We should be able to get that cubic using `as_numer_denom` but it gives an extra factor of `r` in both numerator and denominator for some reason:
```julia
In [150]: expr.as_numer_denom()                                                                                                                               
Out[150]: 
⎛                            3      4                       4⎞
⎝-3⋅Rₘₒₗ⋅T⋅n_go⋅r + 8⋅π⋅γ_w⋅r  + π⋅r ⋅(-4⋅P_g + 4⋅Pₗ), 4⋅π⋅r ⎠
```

If the three roots from the cubic formula are x1, x2 and x3 then what `solveset` returns is:
```julia
In [148]: x1, x2, x3 = symbols('x1:4')                                                                                                                        

In [149]: Complement(Intersection(FiniteSet(x1, x2, x3), Reals), FiniteSet(0))                                                                                
Out[149]: (ℝ ∩ {x₁, x₂, x₃}) \ {0}
```
That's reasonable and is correct but the cubic formula is really complicated and the fact that the solution is wrapped in both an Intersection and a Complement makes it hard to use directly.

The obvious thing to do at this point is to substitute values for the parameters and use .evalf to simplify the result. Substituting in float values we get:
```julia
In [159]: vdict = {n_go: 1e-09, P_l: 101325, T: 300, gamma_w: 0.07168596252716256, P_g: 3534.48011713030, R_mol: 8.31451457896800}                            

In [160]: repr(soln.subs(vdict).evalf())                                                                                                                      
Out[160]: 'Complement(Intersection(FiniteSet(-4.88704239859008e-7 - 0.0277008684143216*450**(1/3)*(-1.0e-9/pi + 1.2202411145945e-17 + sqrt(-1.48898837774682e-34 + (1.2202411145945e-17 - 1.0e-9/pi)**2))**(1/3) - 2.87393919068968e-13*60**(1/3)/(-1.0e-9/pi + 1.2202411145945e-17 + sqrt(-1.48898837774682e-34 + (1.2202411145945e-17 - 1.0e-9/pi)**2))**(1/3), -4.88704239859008e-7 - 2.87393919068968e-13*60**(1/3)/((-1/2 - sqrt(3)*I/2)*(-1.0e-9/pi + 1.2202411145945e-17 + sqrt(-1.48898837774682e-34 + (1.2202411145945e-17 - 1.0e-9/pi)**2))**(1/3)) - 0.0277008684143216*450**(1/3)*(-1/2 - sqrt(3)*I/2)*(-1.0e-9/pi + 1.2202411145945e-17 + sqrt(-1.48898837774682e-34 + (1.2202411145945e-17 - 1.0e-9/pi)**2))**(1/3), -4.88704239859008e-7 - 2.87393919068968e-13*60**(1/3)/((-1/2 + sqrt(3)*I/2)*(-1.0e-9/pi + 1.2202411145945e-17 + sqrt(-1.48898837774682e-34 + (1.2202411145945e-17 - 1.0e-9/pi)**2))**(1/3)) - 0.0277008684143216*450**(1/3)*(-1/2 + sqrt(3)*I/2)*(-1.0e-9/pi + 1.2202411145945e-17 + sqrt(-1.48898837774682e-34 + (1.2202411145945e-17 - 1.0e-9/pi)**2))**(1/3)), Reals), FiniteSet(0))'
```
For some reason evalf has not fully worked. This is something to do with the Complement and Intersection because it works for the FiniteSet:
```julia
In [167]: soln.subs(vdict).args[0].args[1].evalf()                                                                                                            
Out[167]: {-8.88003268871456e-5 + 0.000152957875208464⋅ⅈ, -8.88003268871456e-5 - 0.000152957875208464⋅ⅈ, 0.000176134541054714 + 1.67653450702809e-20⋅ⅈ}
```
It seems that `Intersection` does not even have an .evalf method:
```julia
In [169]: Intersection(FiniteSet(pi), FiniteSet(x))                                                                                                           
Out[169]: {π} ∩ {x}

In [170]: Intersection(FiniteSet(pi), FiniteSet(x)).evalf()                                                                                                   
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-170-ddf35eda9d8f> in <module>
----> 1 Intersection(FiniteSet(pi), FiniteSet(x)).evalf()

AttributeError: 'Intersection' object has no attribute 'evalf'
```
Perhaps that explains why the `Complement` is unable to fully evaluate. We can manually evaluate the expressions like:
```julia
In [172]: soln.replace(lambda e: isinstance(e, Expr), lambda e: e.evalf(subs=vdict))                                                                          
Out[172]: ∅
```
That gives the empty set because the real root has a small imaginary part. We can fix that with
```julia
In [173]: soln.replace(lambda e: isinstance(e, Expr), lambda e: e.evalf(subs=vdict, chop=True))                                                               
Out[173]: {0.000144450498761951}
```
The problem is that there is no general way to avoid imaginary parts when using numerical evaluation with the cubic formula because of casus irreducibilus. When working with the actual polynomial Poly is able to distinguish between real and non-real roots even when working numerically:
```julia
In [175]: Poly(expr.as_numer_denom()[0].subs(vdict), r).nroots()                                                                                              
Out[175]: [0, 0.000182122477993494, -9.17942953565356e-5 - 0.000158143657514284⋅ⅈ, -9.17942953565356e-5 + 0.000158143657514284⋅ⅈ]
```
That does not work though once we have used the cubic formula because we lose the context that this is a root of a polynomial. There is a way to get around that which is if we have a `RootSet` object that represents the set of roots of a polynomial, analogous to RootOf except that it should work for arbitrary polynomials with symbolic coefficients and represents the set of all roots. Personally I would much rather have the return from `solveset` be a simple `RootSet` or `RealRootSet` object than have a complicated mess from the cubic formula.
