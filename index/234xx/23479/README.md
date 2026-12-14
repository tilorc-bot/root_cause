# 23479: Sparse poly gcd fails with `HeuristicGCDFailed('no luck')`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23479](https://github.com/sympy/sympy/issues/23479) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2022-05-09 |
| **Updated** | 2022-05-09 |

## Body

The HEUGCD algorithm fails for this case:
```python
from sympy import *

xs = symbols('x:13')

R, x0, x1, x2, x3, x4, x5, x6, x7, x8, x9, x10, x11, x12 = ring(xs, ZZ)

p1 = (917280*x0*x4*x12**933 - 5640390*x0*x4*x12**905 + 14354685*x0*x4*x12**877 -
        19360440*x0*x4*x12**849 + 14597910*x0*x4*x12**821 -
        5834970*x0*x4*x12**793 + 965925*x0*x4*x12**765 -
        970200*x1*x2*x5*x11**493 + 5904990*x1*x2*x5*x11**479 -
        14883885*x1*x2*x5*x11**465 + 19889640*x1*x2*x5 *x11**451 -
        14862510*x1*x2*x5*x11**437 + 5887890*x1*x2*x5*x11**423 -
        965925*x1*x2*x5*x11**409 - 34300*x1*x2*x7*x11**507 +
        224420*x1*x2*x7*x11 **493 - 607600*x1*x2*x7*x11**479 +
        872200*x1*x2*x7*x11**465 - 700700*x1*x2*x7*x11**451 +
        298900*x1*x2*x7*x11**437 - 52920*x1*x2*x7*x11**423 -
        12005*x1*x2*x10*x11**521 + 72030*x1*x2*x10*x11**507 -
        180075*x1*x2*x10*x11**493 + 240100*x1*x2*x10*x11**479 -
        180075*x1*x2*x10*x11**465 + 72030*x1*x2*x10*x11**451 -
        12005*x1*x2*x10*x11**437 - 929160*x1*x3*x6*x11**489 +
        5699790*x1*x3*x6*x11**475 - 14473485*x1*x3*x6*x11**461 +
        19479240*x1*x3*x6*x11**447 - 14657310*x1*x3*x6*x11**433 +
        5846850*x1*x3*x6*x11**419 - 965925*x1*x3*x6*x11**405 -
        2178*x1*x3*x8*x11**517 + 13068*x1 *x3*x8*x11**503 -
        32670*x1*x3*x8*x11**489 + 43560*x1*x3*x8*x11**475 -
        32670*x1*x3*x8*x11**461 + 13068*x1*x3*x8*x11**447 -
        2178*x1*x3*x8*x11**433 - 4356*x1*x3*x9*x11**503 +
        33660*x1*x3*x9*x11**489 - 102960*x1*x3*x9*x11**475 +
        162360*x1*x3*x9*x11**461 - 140580*x1*x3*x9*x11**447 +
        63756*x1*x3*x9*x11**433 - 11880*x1*x3*x9*x11**419)

p2 = (3889620*x0*x12**1129 - 23337720*x0*x12**1101 + 58344300*x0*x12**1073 -
        77792400*x0*x12**1045 + 58344300*x0*x12**1017 - 23337720*x0*x12** 989 +
        3889620*x0*x12**961)

print(p1.gcd(p2)) # <--- HeuristicGCDFailed('no luck')
```
Output:
```
~/current/sympy/sympy/sympy/polys/heuristicgcd.py in heugcd(f, g)
    116         x = 73794*x * domain.sqrt(domain.sqrt(x)) // 27011
    117 
--> 118     raise HeuristicGCDFailed('no luck')
    119 
    120 def _gcd_interpolate(h, x, ring):

HeuristicGCDFailed: no luck
```
The dense poly routine is slow but returns a gcd of 1 which is correct:
```python
In [5]: %time gcd(p1.as_expr(), p2.as_expr())
CPU times: user 9.76 s, sys: 29.5 ms, total: 9.79 s
Wall time: 9.83 s
Out[5]: 1
```
The `gcd` method should fall back on another routine if HEUGCD fails rather than bombing with an exception. Also this case should really be handled by trivial methods e.g. the denominator consists only of monomials involving `x0` and `x12` and some numerator terms do not involve `x0` or `x12` so the only possible nontrivial gcd is of the coefficients and their gcd is easily seen to be `1`:
```python
In [8]: p1.content()
Out[8]: mpz(1)

In [9]: p2.content()
Out[9]: mpz(3889620)
```
See also #23131

The exception above can be seen in the following:
```python
In [1]: eq = S('-x**(5/7)*(-416*x**(9/7)/9 - 2385*x**(5/7)/49 + 298*x/3)*f(x)/(196*(-x**(6/7) + x)**2*(x**(6/7) + x)**2) + Derivative(f(x), (x, 2))')

In [2]: eq
Out[2]: 
       ⎛       9/7         5/7        ⎞                 
   5/7 ⎜  416⋅x      2385⋅x      298⋅x⎟                 
  x   ⋅⎜- ──────── - ───────── + ─────⎟⋅f(x)     2      
       ⎝     9           49        3  ⎠         d       
- ────────────────────────────────────────── + ───(f(x))
                        2           2            2      
            ⎛   6/7    ⎞  ⎛ 6/7    ⎞           dx       
        196⋅⎝- x    + x⎠ ⋅⎝x    + x⎠                    

In [3]: sol = dsolve(eq)

In [4]: sol
Out[4]: 
        45                                                                 
        ── ⎛                                           ⎛      -11  │     ⎞⎞
        98 ⎜    4/49  ┌─  ⎛1/3, -1/2 │  2/7⎞       ┌─  ⎜1/21, ──── │  2/7⎟⎟
       x  ⋅⎜C₁⋅x    ⋅ ├─  ⎜          │ x   ⎟ + C₂⋅ ├─  ⎜       14  │ x   ⎟⎟
           ⎜         2╵ 1 ⎝   9/7    │     ⎠      2╵ 1 ⎜           │     ⎟⎟
           ⎝                                           ⎝   5/7     │     ⎠⎠
f(x) = ────────────────────────────────────────────────────────────────────
                                             19                            
                                             ──                            
                                             84                            
                                   ⎛ 2/7    ⎞                              
                                   ⎝x    - 1⎠                              

In [5]: checkodesol(eq, sol)
---------------------------------------------------------------------------
HeuristicGCDFailed
```
