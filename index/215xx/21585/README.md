# 21585: Matrix exponential using RootSum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21585](https://github.com/sympy/sympy/issues/21585) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2021-06-07 |
| **Updated** | 2022-07-31 |

## Body

The code below computes a matrix exponential using the inverse Laplace transform and partial fraction expansion. This makes it possible to express the result using `RootSum` rather than in terms of radical or RootOf expressions for the eigenvalues. The method is based on the fact that the matrix exponential is the inverse Laplace transform of the resolvent:
```python
exp(M*t)  ==  L^-1 (s*I - M)^-1
```
The advantage of using `RootSum` is that we can avoid any calculations with explicit expressions for the roots. That means that it is possible to compute the matrix exponential for matrices of any size even if there are symbolic coefficients (although the result will not be valid for degenerate cases).

In essence the method is just this:
```python
In [112]: M = Matrix([[0, 1], [-1, 0]])

In [113]: M
Out[113]: 
⎡0   1⎤
⎢     ⎥
⎣-1  0⎦

In [114]: s = Symbol('s')

In [115]: inverse_laplace_transform((s*eye(2) - M).inv(), s, t)
Out[115]: 
⎡cos(t)⋅θ(t)   sin(t)⋅θ(t)⎤
⎢                         ⎥
⎣-sin(t)⋅θ(t)  cos(t)⋅θ(t)⎦

In [116]: M.exp()
Out[116]: 
⎡cos(1)   sin(1)⎤
⎢               ⎥
⎣-sin(1)  cos(1)⎦

In [117]: (M*t).exp()
Out[117]: 
⎡   ⅈ⋅t    -ⅈ⋅t         ⅈ⋅t      -ⅈ⋅t⎤
⎢  ℯ      ℯ          ⅈ⋅ℯ      ⅈ⋅ℯ    ⎥
⎢  ──── + ─────    - ────── + ───────⎥
⎢   2       2          2         2   ⎥
⎢                                    ⎥
⎢   ⅈ⋅t      -ⅈ⋅t      ⅈ⋅t    -ⅈ⋅t   ⎥
⎢ⅈ⋅ℯ      ⅈ⋅ℯ         ℯ      ℯ       ⎥
⎢────── - ───────     ──── + ─────   ⎥
⎣  2         2         2       2     ⎦
```
However it is implemented differently because:

1. `inverse_laplace_transform` is slow and does not automatically use `RootSum`.
2. The matrix `inv` method is slow.

It should be possible to make other speed improvements:

1. The adjugate matrix has polynomials in `s` of degree less than n. The determinant is a polynomial of degree `n` in `s`. It should be possible to compute the general form of the partial fraction expansion of `(a + b*s + c*s**2 + ... )/det`. Then for each element of the adjugate matrix we could just substitute for `a`, `b`, ... This turns out to be slow though because of slow sparse poly GCD. Instead `apart` is called for each element of the matrix which is also slow.
2. Really the intensive part of this calculation should be computing the inverse matrix. Avoiding the use of a splitting field makes it possible to use DomainMatrix for this.
3. The `inverse_laplace_transform` function is extremely slow. Maybe it should be made faster to handle cases like this. Rational functions are an obvious case that should be efficient.

The code is here:
```python
def expMt(M, t=1):
    """Compute matrix exponential exp(M*t)"""

    assert M.is_square
    N = M.shape[0]
    s = Dummy('s')

    Ms = (s*eye(N) - M)
    Mres = Ms.adjugate() / Ms.det()

    def expMij(i, j):
        """Partial fraction expansion then inverse Laplace transform"""
        Mresij_pfe = apart(Mres[i, j], s, full=True)
        return ilt(Mresij_pfe, s, t)

    return Matrix(N, N, expMij)


def ilt(e, s, t):
    """Fast inverse Laplace transform of rational function including RootSum"""
    a, b, n = symbols('a, b, n', cls=Wild, exclude=[s])

    def _ilt(e):
        if not e.has(s):
            return e
        elif e.is_Add:
            return _ilt_add(e)
        elif e.is_Mul:
            return _ilt_mul(e)
        elif e.is_Pow:
            return _ilt_pow(e)
        elif isinstance(e, RootSum):
            return _ilt_rootsum(e)
        else:
            raise NotImplementedError

    def _ilt_add(e):
        return e.func(*map(_ilt, e.args))

    def _ilt_mul(e):
        coeff, expr = e.as_independent(s)
        if expr.is_Mul:
            raise NotImplementedError
        return coeff * _ilt(expr)

    def _ilt_pow(e):
        match = e.match((a*s + b)**n)
        if match is not None:
            nm, am, bm = match[n], match[a], match[b]
            if nm.is_Integer and nm < 0:
                if nm == 1:
                    return exp(-(bm/am)*t) / am
                else:
                    return t**(-nm-1)*exp(-(bm/am)*t)/(am**-nm*gamma(-nm))
        raise NotImplementedError

    def _ilt_rootsum(e):
        expr = e.fun.expr
        [variable] = e.fun.variables
        return RootSum(e.poly, Lambda(variable, together(_ilt(expr))))

    return _ilt(e)
```
RootSum can give a more compact representation of the result e.g.:
```python
In [71]: M = Matrix([[x, y], [1, 0]])

In [72]: M.exp()
Out[72]: 
⎡                              __________                               __________                                                   __________             
⎢                             ╱  2                                     ╱  2                                                         ╱  2                    
⎢  ⎛       __________⎞  x   ╲╱  x  + 4⋅y    ⎛       __________⎞  x   ╲╱  x  + 4⋅y                        ⎛       __________⎞  x   ╲╱  x  + 4⋅y    ⎛       __
⎢  ⎜      ╱  2       ⎟  ─ - ─────────────   ⎜      ╱  2       ⎟  ─ + ─────────────  ⎛        __________⎞ ⎜      ╱  2       ⎟  ─ + ─────────────   ⎜      ╱  
⎢  ⎜x   ╲╱  x  + 4⋅y ⎟  2         2         ⎜x   ╲╱  x  + 4⋅y ⎟  2         2        ⎜       ╱  2       ⎟ ⎜x   ╲╱  x  + 4⋅y ⎟  2         2         ⎜x   ╲╱  x
⎢  ⎜─ - ─────────────⎟⋅ℯ                    ⎜─ + ─────────────⎟⋅ℯ                   ⎝-x + ╲╱  x  + 4⋅y ⎠⋅⎜─ + ─────────────⎟⋅ℯ                    ⎜─ - ─────
⎢  ⎝2         2      ⎠                      ⎝2         2      ⎠                                          ⎝2         2      ⎠                      ⎝2        
⎢- ────────────────────────────────────── + ──────────────────────────────────────  ─────────────────────────────────────────────────────────── + ──────────
⎢                 __________                               __________                                          __________                                   
⎢                ╱  2                                     ╱  2                                                ╱  2                                          
⎢              ╲╱  x  + 4⋅y                             ╲╱  x  + 4⋅y                                      2⋅╲╱  x  + 4⋅y                                    
⎢                                                                                                                                                           
⎢                              __________           __________                                                                       __________             
⎢                             ╱  2                 ╱  2                                                                             ╱  2                    
⎢                       x   ╲╱  x  + 4⋅y     x   ╲╱  x  + 4⋅y                                                                 x   ╲╱  x  + 4⋅y              
⎢                       ─ - ─────────────    ─ + ─────────────                                          ⎛        __________⎞  ─ + ─────────────   ⎛       __
⎢                       2         2          2         2                                                ⎜       ╱  2       ⎟  2         2         ⎜      ╱  
⎢                      ℯ                    ℯ                                                           ⎝-x + ╲╱  x  + 4⋅y ⎠⋅ℯ                    ⎝x + ╲╱  x
⎢                    - ────────────────── + ──────────────────                                          ─────────────────────────────────────── + ──────────
⎢                           __________           __________                                                              __________                         
⎢                          ╱  2                 ╱  2                                                                    ╱  2                                
⎣                        ╲╱  x  + 4⋅y         ╲╱  x  + 4⋅y                                                          2⋅╲╱  x  + 4⋅y                          

                                      __________⎤
                                     ╱  2       ⎥
________⎞                      x   ╲╱  x  + 4⋅y ⎥
2       ⎟ ⎛       __________⎞  ─ - ─────────────⎥
  + 4⋅y ⎟ ⎜      ╱  2       ⎟  2         2      ⎥
────────⎟⋅⎝x + ╲╱  x  + 4⋅y ⎠⋅ℯ                 ⎥
 2      ⎠                                       ⎥
────────────────────────────────────────────────⎥
                __________                      ⎥
               ╱  2                             ⎥
           2⋅╲╱  x  + 4⋅y                       ⎥
                                                ⎥
                  __________                    ⎥
                 ╱  2                           ⎥
           x   ╲╱  x  + 4⋅y                     ⎥
________⎞  ─ - ─────────────                    ⎥
2       ⎟  2         2                          ⎥
  + 4⋅y ⎠⋅ℯ                                     ⎥
────────────────────────────                    ⎥
      __________                                ⎥
     ╱  2                                       ⎥
 2⋅╲╱  x  + 4⋅y                                 ⎦

In [73]: expMt(M)
Out[73]: 
⎡       ⎛ 2                             a⎞              ⎛ 2                           a⎞   ⎤
⎢RootSum⎝w  - w⋅x - y, a ↦ (a⋅x + 2⋅y)⋅ℯ ⎠     y⋅RootSum⎝w  - w⋅x - y, a ↦ (2⋅a - x)⋅ℯ ⎠   ⎥
⎢─────────────────────────────────────────     ─────────────────────────────────────────   ⎥
⎢                  2                                             2                         ⎥
⎢                 x  + 4⋅y                                      x  + 4⋅y                   ⎥
⎢                                                                                          ⎥
⎢        ⎛ 2                           a⎞          ⎛ 2                ⎛        2      ⎞  a⎞⎥
⎢ RootSum⎝w  - w⋅x - y, a ↦ (2⋅a - x)⋅ℯ ⎠   RootSum⎝w  - w⋅x - y, a ↦ ⎝-a⋅x + x  + 2⋅y⎠⋅ℯ ⎠⎥
⎢ ───────────────────────────────────────   ───────────────────────────────────────────────⎥
⎢                  2                                             2                         ⎥
⎣                 x  + 4⋅y                                      x  + 4⋅y                   ⎦
```
This method is much faster in some cases particularly when there are symbols as in the common case of wanting to compute `exp(M*t)` e.g.:
```python
In [81]: M = randMatrix(4)

In [82]: %time ok = expMt(M, t)
CPU times: user 1.46 s, sys: 17.6 ms, total: 1.47 s
Wall time: 1.51 s

In [83]: %time ok = (M*t).exp()
^C---------------------------------------------------------------------------
KeyboardInterrupt 

In [84]: M
Out[84]: 
⎡17  81  93  77⎤
⎢              ⎥
⎢16  42  39  26⎥
⎢              ⎥
⎢71  64  49  7 ⎥
⎢              ⎥
⎣7   13  6   80⎦
```
This method also works for the case of matrices with symbols that are 5x5 or larger which often fails for the current Jordan form based method due to Abel-Ruffini:
```python
In [85]: M = randMatrix(5)

In [86]: M[0, 0] = x

In [87]: M
Out[87]: 
⎡x   2   82  33  13⎤
⎢                  ⎥
⎢3   96  30  25  82⎥
⎢                  ⎥
⎢54  12  1   31  42⎥
⎢                  ⎥
⎢15  73  74  63  84⎥
⎢                  ⎥
⎣39  32  85  42  97⎦

In [88]: M.exp()
---------------------------------------------------------------------------
NotImplementedError  
...
MatrixError: It is not always possible to express the eigenvalues of a matrix of size 5x5 or higher in radicals. We have CRootOf, but domains other than the rationals are not currently supported. If there are no symbols in the matrix, it should still be possible to compute numeric approximations of the eigenvalues using M.evalf().eigenvals() or M.charpoly().nroots().

In [90]: %time ok = expMt(M, t)
CPU times: user 13.9 s, sys: 254 ms, total: 14.2 s
Wall time: 14.8 s
```
The method naturally handles cases where the expressions for the eigenvalues are simple e.g. the example from #19887:
```python
In [99]: In [26]: a, b, c, d, e = symbols('a:e')
    ...: 
    ...: In [27]: M = Matrix([
    ...:     ...: [      0,    1,       0,    0,       0,    0,    0],
    ...:     ...: [-1/a**2, -2/a,       0,    0,       0,    0,    0],
    ...:     ...: [      0,    0,       0,    1,       0,    0,    0],
    ...:     ...: [      0,    0, -1/b**2, -2/b,       0,    0,    0],
    ...:     ...: [      0,    0,       0,    0,       0,    1,    0],
    ...:     ...: [      0,    0,       0,    0, -1/c**2, -2/c,    0],
    ...:     ...: [    1/d,    0,     1/d,    0,     1/d,    0, -1/e]])

In [100]: M
Out[100]: 
⎡ 0    1    0    0    0    0    0 ⎤
⎢                                 ⎥
⎢-1   -2                          ⎥
⎢───  ───   0    0    0    0    0 ⎥
⎢  2   a                          ⎥
⎢ a                               ⎥
⎢                                 ⎥
⎢ 0    0    0    1    0    0    0 ⎥
⎢                                 ⎥
⎢          -1   -2                ⎥
⎢ 0    0   ───  ───   0    0    0 ⎥
⎢            2   b                ⎥
⎢           b                     ⎥
⎢                                 ⎥
⎢ 0    0    0    0    0    1    0 ⎥
⎢                                 ⎥
⎢                    -1   -2      ⎥
⎢ 0    0    0    0   ───  ───   0 ⎥
⎢                      2   c      ⎥
⎢                     c           ⎥
⎢                                 ⎥
⎢ 1         1         1        -1 ⎥
⎢ ─    0    ─    0    ─    0   ───⎥
⎣ d         d         d         e ⎦

In [101]: %time ok = expMt(M, t)
CPU times: user 6.19 s, sys: 30.5 ms, total: 6.22 s
Wall time: 6.29 s
```
