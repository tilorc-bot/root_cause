# 23665: improved support for polynomials raised to high powers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23665](https://github.com/sympy/sympy/issues/23665) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2022-06-21 |
| **Updated** | 2024-02-16 |

## Body

It seems that the exponentiation of polynomials (in Poly form or as Expr) could be improved by using a recursive calculation (see [presentation of J.C.P. Miller's algorithm](https://www.researchgate.net/profile/Hal-Finkel/publication/45928996_The_differential_transformation_method_and_Miller%27s_recurrence/links/0deec52f388af44aba000000/The-differential-transformation-method-and-Millers-recurrence.pdf)) of the power's coefficients as the power gets large:
```python
def poly_m(p,m):
    "return univariate polynomial p raised to the power of m"
    # https://math.stackexchange.com/questions/2891226/recursive-formula-to-compute-coefficients-of-n-textth-power-of-power-series
    x = p.free_symbols
    assert len(x) == 1
    x = x.pop()
    a = p.all_coeffs()[::-1]
    a,d = zip(*[(i.p,i.q) for i in a])
    lcm = ilcm(*d)
    if lcm !=1:
        from sympy import quo
        return quo(poly_m(p*lcm, m), lcm**m)
    N = len(a)-1
    symmetric = all(a[i] == a[N-i] for i in range(N//2))
    if not symmetric:
        stop = N*m
    else:
        stop, odd = divmod(N*m,2)
    c=[a[0]**m]
    for k in range(1, stop + 1):
        ck = 0
        for j in range(1, min(k, N) + 1):
            ck += ((m + 1)*j - k)*a[j]*c[k - j]
        c.append(ck//(a[0]*k))
    if symmetric:
        c.extend(c[::-1][not odd:])
    return Poly(c[::-1],x)

>>> e = 1 + x**3 + x**11
>>> t=time();a=expand_multinomial(e**20);time()-t
0.9517953395843506

>>> t=time();b=Poly(e)**20;time()-t
0.04680943489074707
>>> t=time();c=poly_m(Poly(e),20);time()-t
0.031205415725708008

>>> t=time();b=Poly(e)**40;time()-t
0.12482571601867676
>>> t=time();c=poly_m(Poly(e),40);time()-t
0.046808481216430664

>>> t=time();b=Poly(e)**80;time()-t
0.49930238723754883
>>> t=time();c=poly_m(Poly(e),80);time()-t
0.09361600875854492
```
See also https://www.sciencedirect.com/science/article/pii/S0022000073800030 and http://www.cecm.sfu.ca/personal/monaganm/papers/SparsePow.pdf

Improvements to the above would include decomposition to reduce the order of the polynomial being expanded, e.g. no need to process 22 coefficients for `1 + x**7 + x**21` when 4 will do. The expansion of an all-ones polynomial can also be improved significantly.

<details><summary><h3>click here to see possible improvements</h3></summary>

```python
def polym(p, m, *, xed=None, x=None, expand=None):
    """return univariate polynomial p raised to the power of m else None
    if assumptions are violated
    """
    # for non-univariate like (a*x**2+b*x+c)**5 this takes longer,
    # 0.6 s vs 0.03 for expand_multinomial
    if xed is None:
        if x is None:
            x = p.free_symbols
            if len(x) > 1:
                if not isinstance(p, Poly):
                    return
                x = set(p.gens)
                if len(x) > 1:
                    return
            if not x:
                return p**m
            x = x.pop()
        if not isinstance(p, Poly):
            p = Poly(p, x)
            e = p.as_expr()
            if not p.free_symbols:
                return e**m
            expr = True
        else:
            e = p.as_expr()
            expr = False
        dom = p.domain
        c, p = factor_terms(e).as_independent(Add, as_Add=False)
        if c != 1:
            return c**m * polym(p, m, xed=(x, expr, dom))
            if expand and expr and rv.is_Mul:
                rv = expand_mul(rv)
            return rv
    else:
        x, expr, dom = xed
    try:
        e = decompose(p)
    except ValueError:
        e = [p]
    if len(e) > 1:
        rv = polym(e.pop(0), m, xed=(x, expr, dom))
        while e:
            rv = rv.subs(x, e.pop(0))
        return rv if expr else Poly(rv, x)
    else:
        e = e.pop()
    a = Poly(e, x).all_coeffs()
    if dom is ZZ:
        c = poly1m_coeffs(len(a), m) if all(i==1 for i in a) else _azze(a, m)
    elif dom is QQ:
        c = _aqqe(a, m)
    else:
        c = _ae(a, m)
    rv = Poly(c, x)
    if expr:
        rv = rv.as_expr()
    return rv


def poly1m_coeffs(k, n):
    """return coefficients of x**1 through x**n*k for (x**1 + x**2 + ... + x**k)**n;
    the results are the same for any k contiguous values with coefficients of 1, e.g.
    (x**a + x**(a+1) + ... + x**(a + k)); the resulting poly can
    be constructed as x**(n*a)*Poly(mrow(k,n), x)
    """
    # https://math.stackexchange.com/a/4478996/122921
    # without symmetry considerations, this will work
    # return [sum((-1)**i*binomial(n,i)*binomial(r-i*k-1,n-1)
    #     for i in range(0,(r-n)//k +1)) for r in range(n,k*n + 1)]
    # but this is better:
    # c = []
    # tot = n*k - n + 1
    # do, rem = divmod(tot,2)
    # do += rem
    # for r in range(n,k*n + 1):
    #     ci = 0
    #     for i in range(0, (r-n)//k +1):
    #         ci += (-1)**i*binomial(n,i)*binomial(r-i*k-1,n-1)
    #     c.append(ci)
    #     do -= 1
    #     if not do:
    #         return c + c[::-1][rem:]
    # and this is even better:
    old = [1]
    for i in range(r):
        last = [0]*(b-1)+old
        for j in range(len(last)):
            last[j] = sum(last[j:j+b])
        old = last
    return old

def _ae(a, m):
    # a[0] is coeff of x**n and a[-1] is coeff if x**0
    a = a[::-1]
    N = len(a) - 1
    symmetric = all(a[i] == a[N - i] for i in range(N // 2))
    if symmetric:
        stop, odd = divmod(N * m, 2)
    else:
        stop = N * m
    c = [a[0]**m]
    for k in range(1, stop + 1):
        ck = 0
        for j in range(1, min(k, N) + 1):
            ck += ((m + 1) * j - k) * a[j] * c[k - j]
        c.append(ck / (a[0] * k))
    if symmetric:
        c.extend(c[::-1][not odd:])
    else:
        c = c[::-1]
    return c

def _aqqe(a, m):
    "return univariate polynomial p raised to the power of m"
    # https://math.stackexchange.com/questions/2891226/recursive-formula-to-compute-coefficients-of-n-textth-power-of-power-series
    d = [i.q for i in a]
    lcm = ilcm(*d)
    d = lcm**m
    a = [i.p * (lcm // i.q) for i in a]
    return [ci // d for ci in _azze(a, m)]


def _azze(a, m):
    "return coefficients of Sum(a[N-i]**x**i, (i, 0, N))**m"
    a = a[::-1]
    N = len(a) - 1
    symmetric = all(a[i] == a[N - i] for i in range(N // 2))
    if symmetric:
        stop, odd = divmod(N * m, 2)
    else:
        stop = N * m
    c = [a[0]**m]
    for k in range(1, stop + 1):
        ck = 0
        for j in range(1, min(k, N) + 1):
            ck += ((m + 1) * j - k) * a[j] * c[k - j]
        c.append(ck // (a[0] * k))
    if symmetric:
        c.extend(c[::-1][not odd:])
    else:
        c = c[::-1]
    return c
```

</details>

This Miller recursion makes for a very efficient method of computing the coefficient of `x**n` in `p**m`; see [here](https://github.com/sympy/sympy/issues/17889#issuecomment-1164119892) using very little storage.
