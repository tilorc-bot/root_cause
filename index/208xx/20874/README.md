# 20874: Port the PRS algorithm to the sparse polynomial implementation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20874](https://github.com/sympy/sympy/issues/20874) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-01-29 |
| **Updated** | 2023-03-24 |

## Body

The sparse polynomial representation uses the dense implementation for many operations even though they should be faster if implemented directly for the sparse implementation:
https://github.com/sympy/sympy/blob/79b34f14bd8b9d7696f6b74e5a8a5e54d746f763/sympy/polys/rings.py#L2400-L2401

The code below defines a function `gcd2` for the greatest common divisor of polynomials which is an adaptation of the PRS algorithm from the dense polynomial implementation so that it works with Expr. It is more efficient than the dense implementation in some cases e.g.:
```python
In [2]: s = symbols('x:100')

In [3]: p1, p2 = sum(s[:51]), sum(s[-51:])

In [4]: %time gcd2(p1, p2)
CPU times: user 5.14 ms, sys: 120 µs, total: 5.26 ms
Wall time: 5.31 ms
Out[4]: 1

In [5]: %time gcd(p1, p2)   # current dense implementation
CPU times: user 43.5 s, sys: 392 ms, total: 43.9 s
Wall time: 44.9 s
Out[5]: 1
```
For other cases it is slower due to using Expr and converting back and forth between Poly and Expr. It would be much more efficient if implemented using the sparse polynomial representation here:
https://github.com/sympy/sympy/blob/79b34f14bd8b9d7696f6b74e5a8a5e54d746f763/sympy/polys/rings.py#L2163-L2171
If we had that in the sparse polynomial representation then I think it would make the sparse representation of rational functions much faster which would also improve the speed of `linsolve`, `Poly` etc.

You can find more information about the internals of the polynomial module in the docs:
https://docs.sympy.org/latest/modules/polys/internals.html
The docs are not very clear about the implementation though so the putative docs in #20637 might be more helpful.

I have adapted the code from here (and added other bits to make it self contained):
https://github.com/sympy/sympy/blob/79b34f14bd8b9d7696f6b74e5a8a5e54d746f763/sympy/polys/euclidtools.py#L450

The code is:
```python
from sympy import *

def gcd2(*p):
    if S.One in p:
        return S.One
    if len(p) == 0:
        raise ValueError
    elif len(p) == 1:
        return p[0]
    elif len(p) == 2:
        if p[0] == p[1]:
            return p[0]
        return gcd_prs(*p)
    else:
        return gcd2(gcd(p[0], p[1]), *p[2:])

def main_variable(p1, p2):
    syms1, syms2 = p1.free_symbols, p2.free_symbols
    for s in syms1 - syms2:
        return s
    for s in syms2 - syms1:
        return s
    x = next(iter(syms1 | syms2), None)
    return x

def coeffs(p):
    if not p.free_symbols:
        return [p]
    else:
        return Poly(p).coeffs()

def coeffsx(p, x):
    return Poly(p, x).coeffs()

def primitive2(p, x):
    c = Poly(p, x).coeffs()
    g = gcd2(*c)
    return g, expand_mul(exquo(p, g, x))

def gcd_prs(p1, p2):
    p1, p2 = expand(p1), expand(p2)
    x = main_variable(p1, p2)
    if x is None:
        # No symbols or no symbols in common
        # gcd of coefficients in ground domain
        cs = set(coeffs(p1) + coeffs(p2))
        return gcd(cs)

    # main variable not found in one poly
    if not p2.has(x):
        return gcd2(*(coeffsx(p1, x) + [p2]))
    if not p1.has(x):
        return gcd2(*(coeffsx(p2, x) + [p1]))

    c1, pp1 = primitive2(p1, x)
    c2, pp2 = primitive2(p2, x)

    h = subresultants2(pp1, pp2, x)[-1]
    c = gcd2(c1, c2)

    if LC(h, x).as_coeff_Mul()[0].is_negative:
        h = -h

    _, h = primitive2(h, x)
    h = expand_mul(h * c)

    return h

def subresultants2(f, g, x):
    n = degree(f, x)
    m = degree(g, x)

    if n < m:
        f, g = g, f
        n, m = m, n

    if f == 0:
        return 0, 0

    if g == 0:
        return f, 1

    R = [f, g]
    d = n - m

    b = (-1) ** (d + 1)

    h = prem2(f, g, x)
    h = expand_mul(h * b)

    lc = LC(g, x)
    c = lc ** d

    S = [1, c]
    c = -c

    while h:
        k = degree(h, x)
        R.append(h)

        f, g, m, d = g, h, k, m-k

        b = expand_mul(-lc * c**d)

        h = prem2(f, g, x)
        h = expand_mul(exquo(h, b, x))

        lc = LC(g, x)

        if d > 1:
            p = (-lc) ** d
            q = c ** (d-1)
            c = p ** q
        else:
            c = -lc

        S.append(-c)

    return R

def prem2(f, g, x):
    df = degree(f, x)
    dg = degree(g, x)

    if dg < 0:
        raise ZeroDivisionError

    r, dr = f, df

    if df < dg:
        return r

    N = df - dg + 1

    lc_g = LC(g, x)

    while True:
        lc_r = LC(r, x)
        j, N = dr - dg, N - 1

        R = expand_mul(r * lc_g)
        G = expand_mul(g * lc_r * x**j)
        r = R - G

        _dr, dr = dr, degree(r, x)

        if dr < dg:
            break
        elif not (dr < _dr):
            raise ValueError

    c = lc_g ** N

    return expand_mul(r * c)
```
