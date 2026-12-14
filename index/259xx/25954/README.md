# 25954: Solving trig equations using polynomial systems and Gröbner bases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25954](https://github.com/sympy/sympy/issues/25954) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2023-12-04 |
| **Updated** | 2023-12-20 |

## Body

(I think it's worthwhile to keep this comment around in a more prominent way.)

As an aside I think that the whole approach of solveset's trig handling is broken. It would be better to handle these things using polynomials and to return RootOf rather than using Cardano's formulae.

This is how it should be done:
```python
In [5]: eq = sin(x)*cos(x/2)-1

In [6]: eqy = eq.subs(x, 2*y)

In [7]: eqy
Out[7]: sin(2⋅y)⋅cos(y) - 1

In [8]: eqy = TR11(eqy)

In [9]: eqy
Out[9]: 
            2       
2⋅sin(y)⋅cos (y) - 1

In [10]: s, c = symbols('s, c')

In [11]: rep = {sin(y):s, cos(y):c}

In [12]: eqs = [eqy.subs(rep), s**2 + c**2 - 1]

In [13]: eqs
Out[13]: 
⎡   2         2    2    ⎤
⎣2⋅c ⋅s - 1, c  + s  - 1⎦

In [15]: groebner(eqs)
Out[15]: 
             ⎛⎡   4      2         6      4    ⎤                           ⎞
GroebnerBasis⎝⎣2⋅c  - 2⋅c  + s, 4⋅c  - 4⋅c  + 1⎦, s, c, domain=ℤ, order=lex⎠
```
Now we can solve the second equation with RootOf for c and substitute into the first for c:
```python
In [15]: groebner(eqs)
Out[15]: 
             ⎛⎡   4      2         6      4    ⎤                           ⎞
GroebnerBasis⎝⎣2⋅c  - 2⋅c  + s, 4⋅c  - 4⋅c  + 1⎦, s, c, domain=ℤ, order=lex⎠

In [16]: gb = groebner(eqs)

In [17]: cvals = all_roots(gb[-1])

In [18]: for v in cvals: print(v)
CRootOf(4*x**6 - 4*x**4 + 1, 0)
CRootOf(4*x**6 - 4*x**4 + 1, 1)
CRootOf(4*x**6 - 4*x**4 + 1, 2)
CRootOf(4*x**6 - 4*x**4 + 1, 3)
CRootOf(4*x**6 - 4*x**4 + 1, 4)
CRootOf(4*x**6 - 4*x**4 + 1, 5)

In [19]: for v in cvals: print(v.n())
-0.860716618623568 - 0.176100564369479*I
-0.860716618623568 + 0.176100564369479*I
0.860716618623568 - 0.176100564369479*I
0.860716618623568 + 0.176100564369479*I
-0.647798871261042*I
0.647798871261042*I
```
In this representation we know precisely when things are real or imaginary or not. We don't have to use RootOf but we should use a system of polynomial equations for trig equations like this.

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/issues/25941#issuecomment-1832870931_
            
