# 14494: make better decisions for minpoly based on domain

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14494](https://github.com/sympy/sympy/issues/14494) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-03-13 |
| **Updated** | 2019-02-26 |

## Body

#14382 gives
```
>>> minimal_polynomial(I, x, domain=QQ.algebraic_field(I))
x - I
```
instead of
```
x**2 + 1
```
but @jksuom noted: 
private methods like _minpoly_exp(ex, x) ... ignore the dom argument.

 @skirpichev suggested:
"...you could "sanitize" output of minpoly helpers: factorize one over specified dom (if it's badly supported) and select appropriate factor with _choose_factor()." Also, "[A more] systematic workaround may be using compose=False algorithm (currently, it doesn't support anything except Q) for algebraic extensions."

## example 
```

In [11]: minimal_polynomial(exp(I*pi/3), x, domain=QQ.algebraic_field(sqrt(3)*I))
Out[11]: 
 2        
x  - x + 1

In [12]: factor(_, extension=sqrt(3)*I)
Out[12]: 
⎛          ___  ⎞ ⎛          ___  ⎞
⎜    1   ╲╱ 3 ⋅ⅈ⎟ ⎜    1   ╲╱ 3 ⋅ⅈ⎟
⎜x - ─ - ───────⎟⋅⎜x - ─ + ───────⎟
⎝    2      2   ⎠ ⎝    2      2   ⎠
```
