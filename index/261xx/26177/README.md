# 26177: Finding rational solutions of polynomial inequalities

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26177](https://github.com/sympy/sympy/issues/26177) |
| **State** | open |
| **Labels** | `assumptions`, `polys`, `solvers.inequalities` |
| **Opened** | 2024-02-05 |
| **Updated** | 2024-02-10 |

## Body

This is a simple implementation of the operation described in https://github.com/sympy/sympy/issues/26162#issuecomment-1925752873.

This is essentially a simplified version of a cylindrical algebraic decomposition but with one major restriction which is that it is only for strict inequalities and not equations or non-strict inequalities. This restriction simplifies the problem massively by allowing to work mostly only with rational numbers. Regardless of this limitation I still think that a function that can do this would be a very useful addition to SymPy.

Given a set of polynomials the method below finds example points giving rise to all combinations of the polynomials having different signs:
```python
In [6]: for c, p in find_poly_sign([x**2 + y**2 - 1, x - y], [x, y]): print(p, And(*c))
{x: -3, y: -2} (x - y < 0) & (x**2 + y**2 - 1 > 0)
{x: -1, y: -2} (x - y > 0) & (x**2 + y**2 - 1 > 0)
{x: 0, y: -3/4} (x - y > 0) & (x**2 + y**2 - 1 < 0)
{x: -1/2, y: 0} (x - y < 0) & (x**2 + y**2 - 1 < 0)

In [7]: for c, p in find_poly_sign([x**2 + y**2 - 1, x*y], [x, y]): print(p, And(*c))
{x: -1, y: -2} (x*y > 0) & (x**2 + y**2 - 1 > 0)
{x: 1, y: -2} (x*y < 0) & (x**2 + y**2 - 1 > 0)
{x: -1/2, y: -1/2} (x*y > 0) & (x**2 + y**2 - 1 < 0)
{x: 1/2, y: -1/2} (x*y < 0) & (x**2 + y**2 - 1 < 0)

In [8]: for c, p in find_poly_sign([x - 1, x - 2], [x, y]): print(p, And(*c))
{x: 0, y: 0} (x - 2 < 0) & (x - 1 < 0)
{x: 3/2, y: 0} (x - 1 > 0) & (x - 2 < 0)
{x: 3, y: 0} (x - 2 > 0) & (x - 1 > 0)
```
This is useful for several reasons. One reason is that we can use the numerical values to check some condition that is known to depend only on the signs of the polynomials. Another reason is that this method already proves that the inequalities are or are not satisfiable. The output can also be viewed as a truth table that can be used to determine whether some inequalities imply others etc so you could use this to simplify a system of inequalities or to do something like `ask(x**2+y**2 > 7, [x+y>2, x**2+y>10])` e.g.:
```python
In [10]: for c, p in find_poly_sign([x**2 + y**2 - 7, x + y - 2, x**2 + y - 10], [x, y]): print(p, An
    ...: d(*c))
{x: -4, y: -3} (x + y - 2 < 0) & (x**2 + y - 10 > 0) & (x**2 + y**2 - 7 > 0)
{x: 0, y: -3} (x + y - 2 < 0) & (x**2 + y - 10 < 0) & (x**2 + y**2 - 7 > 0)
{x: 6, y: -3} (x + y - 2 > 0) & (x**2 + y - 10 > 0) & (x**2 + y**2 - 7 > 0)
{x: 0, y: -2} (x + y - 2 < 0) & (x**2 + y - 10 < 0) & (x**2 + y**2 - 7 < 0)
{x: 13/4, y: -1} (x + y - 2 > 0) & (x**2 + y - 10 < 0) & (x**2 + y**2 - 7 > 0)
{x: 2, y: 1} (x + y - 2 > 0) & (x**2 + y - 10 < 0) & (x**2 + y**2 - 7 < 0)
```
This shows that `(x + y - 2 > 0) & (x**2 + y - 10 > 0) --> (x**2 + y**2 - 7 > 0)`.

This is the code. It likely has bugs and can certainly be made more efficient. I just wanted to put this here for discussion for now so that the code can be improved later:
```python
def find_poly_sign(exprs: list[Expr], syms: list[Expr]) -> list[dict[Expr, Expr]]:
    """Find candidate points giving different signs to a set of polynomials.

    >>> from sympy.abc import x, y
    >>> find_poly_sign([x**2 + y**2, x - y], [x, y])
    [([x**2 + y**2 > 0, x - y < 0], {x: -2, y: -1}),
     ([x**2 + y**2 > 0, x - y > 0], {x: 0, y: -1})]
    """
    if not exprs:
        return [([], {s: S.Zero for s in syms})]
    polys, _ = parallel_poly_from_expr(exprs, syms, domain=QQ)
    candidates = _find_poly_sign(polys, syms)
    seen = set()
    results = []
    for candidate in candidates:
        key = tuple(sign(p.subs(candidate)) for p in polys)
        if key in seen:
            continue
        seen.add(key)
        polyvals = [e > 0 if k > 0 else e < 0 for e, k in zip(exprs, key)]
        polyvals = [i.canonical for i in polyvals]
        results.append((polyvals, candidate))
    return results


def _find_poly_sign(polys: list[Poly], syms: list[Expr]) -> list[dict[Expr, Expr]]:
    """Find candidate points giving different signs to a set of polynomials.
    """
    # No conditions to satisfy. Return (0, 0, ...)
    if not polys:
        return [{s: S.Zero for s in syms}]

    sym, rest = syms[0], syms[1:]

    # Base case: univariate polynomial. Find points numerically
    if not rest:
        [sym] = syms
        vals = _find_poly_sign_univariate(polys, sym)
        return [{sym: val} for val in vals]

    # Project out this variable and solve recursively for the others
    polys_proj = []
    for poly in polys:
        if poly.degree() > 0:
            polys_proj.append(poly.resultant(poly.diff()))
        else:
            polys_proj.append(poly(1))
    for n, poly1 in enumerate(polys):
        for poly2 in polys[n + 1:]:
            if poly1.degree() > 0 and poly2.degree() > 0:
                polys_proj.append(poly1.resultant(poly2))

    #polys_proj = [p for p in polys_proj if p.degree() > 0]

    instances_proj = _find_poly_sign(polys_proj, syms[1:])

    # For each candidate we can solve numerically for sym
    instances = []
    for inst_proj in instances_proj:
        polys_lift = [p.subs(inst_proj) for p in polys]
        #polys_lift = [p for p in polys_lift if p.degree() > 0]
        vals = _find_poly_sign_univariate(polys_lift, syms[0])
        for val in vals:
            instances.append({sym: val, **inst_proj})

    return instances


def _find_poly_sign_univariate(polys: list[Poly], sym: Expr):
    """Find numbers between which the polys change sign."""
    zeros = sorted(set().union(*[p.real_roots() for p in polys]))
    if not zeros:
        return [S.Zero]
    points = []
    points.append(_find_num_less(zeros[0]))
    for z1, z2 in zip(zeros[:-1], zeros[1:]):
        points.append(_find_num_between(z1, z2))
    points.append(_find_num_greater(zeros[-1]))
    return points


def _find_num_between(a: Expr, b: Expr) -> Expr:
    """Find a number between a and b where a and b are Rational or RootOf."""
    inf = floor(a)
    sup = ceiling(b)
    assert inf < sup
    diff = sup - inf
    if diff > 1:
        return (inf + sup) // 2
    mid = (inf + sup) / 2
    while not (a < mid < b):
        if mid <= a:
            inf = mid
        else:
            sup = mid
        mid = (inf + sup) / 2
    return mid


def _find_num_less(a: Expr) -> Expr:
    """Find a number less than a where a is Rational or RootOf."""
    inf = floor(a)
    if inf == a:
        inf -= 1
    return inf


def _find_num_greater(a: Expr) -> Expr:
    """Find a number greater than a where a is Rational or RootOf."""
    sup = ceiling(a)
    if sup == a:
        sup += 1
    return sup
```
