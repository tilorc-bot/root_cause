# 20423: Explicit formula for partial fraction decomposition of x^n - 1 and x^n + 1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20423](https://github.com/sympy/sympy/issues/20423) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-11-13 |
| **Updated** | 2020-11-13 |

## Body

I have seen that sympy's partial fraction decompositions hangs with `apart(1/(x**7-1), extension=cos(2*pi/7))` with algebraic extensions, or giving unsimplified result like
```
n = 5
apart(1/(x**n - 1), extension=exp(I*2*pi/n))
```
![image](https://user-images.githubusercontent.com/34944973/99060968-31034080-25e4-11eb-8f5e-2879092f8869.png)


Often, for some polynomials, I see there is no need to use any algebraic methods to partial fraction decomposition, but can use explicit formula table like below.

```
from sympy import *


def partfrac_a(x, n, m):
    """Partial fraction decomposition of $x^{m} / (x^{n} - 1), m < n$"""
    if m >= n:
        assert False
        
    w = exp(2*pi*I/n)
    w = [w**k for k in range(n)]
    a = [w[k]**(m + 1) / n for k in range(n)]
    return sum([a[k] / (x - w[k]) for k in range(n)], S.Zero)


def partfrac_b(x, n, m):
    """Partial fraction decomposition of $x^{m} / (x^{n} + 1), m < n$"""
    if m >= n:
        assert False
    
    w0 = exp(pi*I/n)
    w = exp(2*pi*I/n)
    w = [w0 * w**k for k in range(n)]
    a = [-w[k]**(m + 1) / n for k in range(n)]
    
    return sum([a[k] / (x - w[k]) for k in range(n)], S.Zero)


def partfrac_c(x, n, m):
    """Real partial fraction decomposition of $x^{m} / (x^{n} - 1), m < n$"""
    if m >= n:
        assert False
    
    if n % 2 == 1:
        a = Rational(1, n)
        b = [Rational(2, n) * cos(2*pi/n*k*(m + 1)) for k in range(1, (n+1)//2)]
        c = [Rational(-2, n) * cos(2*pi/n*k*m) for k in range(1, (n+1)//2)]
        
        first = a / (x - 1)
        others = [(b[k-1]*x + c[k-1]) / (x**2 - 2*cos(2*pi/n*k)*x + 1) for k in range(1, (n+1)//2)]
        others = sum(others, S.Zero)
        return first + others
    else:
        a = Rational(1, n)
        b = Rational((-1)**(m + 1), n)
        c = [Rational(2, n) * cos(2*pi/n*k*(m + 1)) for k in range(1, n//2)]
        d = [Rational(-2, n) * cos(2*pi/n*k*m) for k in range(1, n//2)]
        
        first = a / (x - 1) + b / (x + 1)
        others = [(c[k-1]*x + d[k-1]) / (x**2 - 2*cos(2*pi/n*k)*x + 1) for k in range(1, n//2)]
        others = sum(others, S.Zero)
        return first + others


def partfrac_d(x, n, m):
    """Real partial fraction decomposition of $x^{m} / (x^{n} + 1), m < n$"""
    if m >= n:
        assert False
    
    if n % 2 == 1:
        a = Rational(-(-1)**(m + 1), n)
        b = [Rational(-2, n) * cos(pi/n*(2*k + 1)*(m + 1)) for k in range(0, (n-1)//2)]
        c = [Rational(2, n) * cos(pi/n*(2*k + 1)*(m)) for k in range(0, (n-1)//2)]
        
        first = a / (x + 1)
        others = [(b[k]*x + c[k]) / (x**2 - 2*cos(pi/n*(2*k + 1))*x + 1) for k in range(0, (n-1)//2)]
        others = sum(others, S.Zero)
        return first + others
    else:
        a = [Rational(-2, n) * cos(pi/n*(2*k + 1)*(m + 1)) for k in range(0, n//2)]
        b = [Rational(2, n) * cos(pi/n*(2*k + 1)*(m)) for k in range(0, n//2)]
        others = [(a[k]*x + b[k]) / (x**2 - 2*cos(pi/n*(2*k + 1))*x + 1) for k in range(0, n//2)]
        others = sum(others, S.Zero)
        return others
```

Besides the complex partial fraction decomposition,
Real partial fraction with cosine have applications like representing the integrals of `x**m / (x**n - 1) ` without complex logarithms, like in Gradshteyn and Ryzhik 2.146.

I could verify with sympy that my code works with a few key powers `1, 2, 3, 4, 5, 6, 8`, but could not verify that it works with other powers because sympy hangs for dealing with tons of root-of-unity or trigonometric expressions.

```
x = Symbol('x', real=True)
for frac_func in [partfrac_a, partfrac_b, partfrac_c, partfrac_d]:
    for n in range(1, 7):
        for m in range(n):
            print(n, m)
            expr = frac_func(x, n, m)
            new = expr.together().expand(denom=True).expand(numer=True).expand(complex=True).together().cancel()
            display(new)

    n = 8
    for m in range(n):
        print(n, m)
        expr = frac_func(x, n, m)
        new = expr.together().expand(denom=True).expand(numer=True).expand(complex=True).together().cancel()
        display(new)
```
