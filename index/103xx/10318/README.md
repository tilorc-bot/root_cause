# 10318: request: new function rectangular matrix determinant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10318](https://github.com/sympy/sympy/issues/10318) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2015-12-26 |
| **Updated** | 2016-01-14 |

## Body

Hi all, first happy day.

Well i wanna request this new function to sympy, i don't use python but i works with octave and symbolic package, it uses sympy (layer octave/sympy).

well i know strict talking non-square matrix don't have determinant but actually it have a solution with some conditions (columns>=rows) and with the jacobian interpretation, one of the reazon to why i think it should be implemented is, ppl don't use if don't see it or don't know it exist, so although can be very easy formula i think can help here.

formula:

```
det(m)=det(m*m')^(1/2)
Conditions: Columns=>Rows, Always Positive Solution (or think it as absolute value)
m' transpose of m
```

Well with jacobian interpretation i mean the result its the representation of the space betwen vectors, ex, if we have 2 vectors in 3 dimentions, both can be rotated to two dimentions and recalculated the determinant to get the space, this is a simplification of that, its very ussefull and a super advantaje its it works with multi-dimentional equations, actually we use cross option to get this, but it have this limitations (3 dims), now a practical example (in octave and without complex nmbers)(det funcion overloaded with up formula, call it as you like):

This is to get the area of an sphere, we make the matrix with the differencials.

```
syms r a b
x=r*sin(a)*cos(b)
y=r*sin(a)*sin(b)
z=r*cos(a)
u=[diff(x, a) diff(y, a) diff(z, a);diff(x, b) diff(y, b) diff(z, b)]
u = (sym 2×3 matrix)

  ⎡r⋅cos(a)⋅cos(b)   r⋅sin(b)⋅cos(a)  -r⋅sin(a)⎤
  ⎢                                            ⎥
  ⎣-r⋅sin(a)⋅sin(b)  r⋅sin(a)⋅cos(b)      0    ⎦

#last line is [0 0 0] diff on constant r
octave:58> simplify(det(u))
warning: Using rat() heuristics for double-precision input (is this what you wanted?)
warning: called from
    sym at line 221 column 7
    detm at line 5 column 2
ans = (sym)

     ____________
    ╱  4    2    
  ╲╱  r ⋅sin (a) 
```

As you can see you get the same value of the the normal jacobian calculation and this method.

Docs:
https://en.wikipedia.org/wiki/Determinant
check Volume and Jacobian determinant

https://www.math.uchicago.edu/~may/VIGRE/VIGRE2007/REUPapers/FINALAPP/Peng.pdf

Cya.

