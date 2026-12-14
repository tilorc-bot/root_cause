# 28602: Problems with numerical evaluation of solution to algebraic equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28602](https://github.com/sympy/sympy/issues/28602) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2025-11-15 |
| **Updated** | 2025-12-19 |

## Body

I'm not sure what exactly causes the problems here.

The following gives a system of linear equations having algebraic coefficients that linsolve can solve (I think using the EX domain):
```python
from sympy import symbols, Symbol, sqrt, linsolve, S, linear_eq_to_matrix, Matrix

cA = symbols('x:8')

d = Symbol('d')

eqs = [
(-6*cA[3]*sqrt((-(4*sqrt(3)-7)*d)+104*sqrt(3)-181))-3**(S(3)/2)*cA[7]*d+4*cA[7]*d-71*d+26*3**(S(3)/2)*cA[7]-104*cA[7]+544,

 5*cA[3]*sqrt((-(4*sqrt(3)-7)*d)+104*sqrt(3)-181)-6*cA[2]*sqrt((-(4*sqrt(3)-7)*d)+104*sqrt(3)-181)-sqrt(7-4*sqrt(3))*cA[7]*d
 -3**(S(3)/2)*cA[6]*d+4*cA[6]*d+26*d+26*sqrt(7-4*sqrt(3))*cA[7]+26*3**(S(3)/2)*cA[6]
 -104*cA[6]+115,


(-cA[3]*sqrt((-(4*sqrt(3)-7)*d)+104*sqrt(3)-181))+5*cA[2]*sqrt((-(4*sqrt(3)-7)*d)+104*sqrt(3)-181)
-6*cA[1]*sqrt((-(4*sqrt(3)-7)*d)+104*sqrt(3)-181)-sqrt(7-4*sqrt(3))*cA[6]*d
-3**(S(3)/2)*cA[5]*d+4*cA[5]*d-d+26*sqrt(7-4*sqrt(3))*cA[6]+26*3**(S(3)/2)*cA[5]
-104*cA[5]+66,

 (-cA[2]*sqrt((-(4*sqrt(3)-7)*d)+104*sqrt(3)-181))+5*cA[1]*sqrt((-(4*sqrt(3)-7)*d)+104*sqrt(3)-181)-sqrt(7-4*sqrt(3))*cA[5]*d
 -3**(S(3)/2)*cA[4]*d+4*cA[4]*d-2*d+26*sqrt(7-4*sqrt(3))*cA[5]+26*3**(S(3)/2)*cA[4]
 -104*cA[4]-7,

 (-cA[1]*sqrt((-(4*sqrt(3)-7)*d)+104*sqrt(3)-181))-sqrt(7-4*sqrt(3))*cA[4]*d+26*sqrt(7-4*sqrt(3))*cA[4]+2

]

syms = [cA[5], cA[4], cA[3], cA[2], cA[1]]

[sol] = linsolve(eqs, syms)
```
The first element of the solution is this expression containing 2 symbols:
```python
>>> print(sol[0])
-256462537530*x6/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036) - 40492301550*sqrt(3)*x6*sqrt(7 - 4*sqrt(3))/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036) + 70134723600*x6*sqrt(7 - 4*sqrt(3))/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036) + 148068715080*sqrt(3)*x6/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036) - 162426273769*x7/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036) - 25645124315*sqrt(3)*x7*sqrt(7 - 4*sqrt(3))/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036) + 44418658280*x7*sqrt(7 - 4*sqrt(3))/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036) + 93776852884*sqrt(3)*x7/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036) - 163318949585*sqrt(3)/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036) - 115058901601*sqrt(7 - 4*sqrt(3))/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036) + 66429287812*sqrt(3)*sqrt(7 - 4*sqrt(3))/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036) + 282876718520/(-177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036)

In [83]: print(sol[0].free_symbols)
{x6, x7}
```
Numerically evaluating this expression or various simplifications of it give wildly different results:
```python
In [86]: sol[0].evalf()
Out[86]: nan

In [87]: sol[0].together().evalf()
Out[87]: -0.777777777777778⋅x₆ - 0.166666666666667⋅x₇ - 0.222222222222222

In [88]: sol[0].factor().evalf()
Out[88]: -0.888888888888889⋅x₆ - 0.555555555555556

In [89]: sol[0].factor(extension=True).evalf()
Out[89]: -0.03125⋅x₆ - 0.0197916666666667⋅x₇ - 0.399947743184037
```
The expression here is an add so we can look at the sum of individual terms:
```
In [90]: [t.evalf() for t in sol[0].args]
Out[90]: 
[2.3065865063435e+17, zoo⋅x₆, -2.3065865063435e+17, zoo⋅x₇, -2.51388390772111e+16, zoo⋅x₇, 2.513883 ↪

↪ 90772111e+16, zoo⋅x₆, zoo⋅x₇, zoo⋅x₆, zoo⋅x₆, zoo⋅x₇]
```
The various `zoo` suggest that there is division by zero but there is not:
```python
In [92]: sol[0].args[1]
Out[92]: 
                                   -256462537530⋅x₆                                     
────────────────────────────────────────────────────────────────────────────────────────
                                 __________                    __________               
-177682458096⋅√3 - 84161668320⋅╲╱ 7 - 4⋅√3  + 48590761860⋅√3⋅╲╱ 7 - 4⋅√3  + 307755045036

In [93]: sol[0].args[1].evalf()
Out[93]: zoo⋅x₆
```
The expression in the denominator is not zero:
```python
e = -177682458096*sqrt(3) - 84161668320*sqrt(7 - 4*sqrt(3)) + 48590761860*sqrt(3)*sqrt(7 - 4*sqrt(3)) + 307755045036
```
```python
In [116]: e.evalf()
Out[116]: 1.22638677431799e-6

In [117]: e.evalf(50)
Out[117]: 0.0000012263867743179891630489991506992051957046839313360

In [118]: (1/e).evalf()
Out[118]: 815403.444444444

In [119]: (x/e).evalf()
Out[119]: zoo⋅x

In [120]: (x/e).evalf(50)
Out[120]: 815403.4444444445233016187190065051000224605662179⋅x
```
The `(x/e).evalf()` case is definitely an evalf bug. You can see why it is difficult for evalf:
```python
In [121]: e
Out[121]: 
                                 __________                    __________               
-177682458096⋅√3 - 84161668320⋅╲╱ 7 - 4⋅√3  + 48590761860⋅√3⋅╲╱ 7 - 4⋅√3  + 307755045036

In [122]: [t.evalf() for t in e.args]
Out[122]: [307755045036.0, -307755045036.0, -22551051060.0, 22551051060.0]
```
There are large positive and negative expressions that should cancel but not exactly. I haven't shown enough digits above:
```python
In [123]: for t in sorted(e.args, key=abs): print(t.evalf(30))
-22551051060.0000036673637781896
22551051060.0000042347069291081
-307755045035.999999340956376600
307755045036.000000000000000000
```
In principle this sort of thing should not be a problem for evalf because it can just use more precision but there must be a bug somewhere in the code that estimates the magnitude of the errors in the sum (presumably in the `evalf_add` function).
