# 14884: Sorting of symbolic polynomial roots

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14884](https://github.com/sympy/sympy/issues/14884) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-07-09 |
| **Updated** | 2019-02-09 |

## Body

Poly.all_roots() in sympy currently can't return symbolic roots (except for linear equations, maybe), but ``roots()`` can.  Is this possible to make root order here consistent with root order with numerical coefficients?  This should be especially useful if all_roots() got support for symbolic roots.

Currently, sorting seems to be arbitrary and not consistent with numerical sorting.  This seems to be apparent for simple substitution:
```
In [14]: p = Poly(x**2 + 2*y*x - 1, x)

In [15]: roots(p, multiple=True)
Out[15]: 
⎡        ________          ________⎤
⎢       ╱  2              ╱  2     ⎥
⎣-y + ╲╱  y  + 1 , -y - ╲╱  y  + 1 ⎦

In [16]: [_.subs(y, 1 + I).n() for _ in _15]
Out[16]: [0.272019649514069 - 0.213848622242577⋅ⅈ, -2.27201964951407 - 1.78615137775742⋅ⅈ]
```

But in the given example, for quadratic equation, it's clearly possible to make symbolic and numerical order - consistent, i.e. substitution shouldn't broke it.  Take Diofant example:
```
In [1]: p = Poly(x**2 + 2*y*x - 1, x);p
Out[1]: Poly(x**2 + 2*y*x - 1, x, domain='ZZ[y]')

In [2]: p.all_roots()
Out[2]: 
⎡        ________          ________⎤
⎢       ╱  2              ╱  2     ⎥
⎣-y - ╲╱  y  + 1 , -y + ╲╱  y  + 1 ⎦

In [3]: [_.subs(y, 1 + I).n() for _ in _2]
Out[3]: [-2.27201964951407 - 1.78615137775742⋅ⅈ, 0.272019649514069 - 0.213848622242577⋅ⅈ]
```

I suspect, this is possible also for cubic and quartic cases as well.  Or not?!
