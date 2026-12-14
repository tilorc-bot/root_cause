# 17889: compute coefficient for powers with polynomial base

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17889](https://github.com/sympy/sympy/issues/17889) |
| **State** | open |
| **Labels** | `combinatorics` |
| **Opened** | 2019-11-13 |
| **Updated** | 2024-02-16 |

## Body

Currently there is no way to get the coefficient of a term of a polynomial raised to a symbolic power. This was raised at this [SO question](https://stackoverflow.com/questions/58776517/expanding-polynomial-with-variable-exponent-in-sympy). This is a possible way of doing this (though I am not sure of a particular use):

<details><summary><h3>click to see unicoeff</h3></summary>

```python
def mc(n, k):
    return factorial(n)/prod(map(factorial, k))

def partition(e, t, dense=False):
    """yield the multiples of the sorted values in e that add to t

    Examples
    ========

    >>> list(partition((6,9,20), 43))
    []
    >>> list(partition((6,9,20), 44))  # 44=6+2*9+20 and 44 = 4*6 + 20
    [[1, 2, 1], [4, 0, 1]]

    If e is equivalent to range(1,n) or has only a few missing exponents
    (i.e. is not sparse) and/or has many small elements and t is large,
    then it might be better to use (and can be selected with dense=True):

    >>> from utilities.iterables import partitions
    >>> e, t = (6,9,20), 44  # same as before (for demonstration purpose)
    >>> [[i[k] for k in e] for i in partitions(t, t//min(e), max(e)) if all(k in e for k in i)]
    [[1, 2, 1], [4, 0, 1]]
    """
    def _(e,t):
        m,r = divmod(t, e[0])
        if len(e) == 1:
            if not r: yield [t//e[0]]
        else:
          for m in range(m+1):
            for g in _(e[1:],t-m*e[0]):
                yield [m] + g
    e = list(sorted([i for i in e if i]))
    if dense:
        from sympy.utilities.iterables import partitions
        for i in partitions(t, t//min(e), max(e)):
            if all(k in e for k in i):
                yield [i[k] for k in e]
    else:
        for i in _(e,t):
            yield i


def unicoeff(eq, t, x=None, *, dense=False):
    """return the coefficient of x**t for eq raised to the nth power.
    
    `dense` controls how the partitions of t are computed. If the
    exponents are many (and t is large) then it might be better to
    use `dense=True`.

    Examples
    ========

    >>> from sympy.abc import x, n, a, b
    >>> eq = 2 + x + x**2
    >>> unicoeff(eq, 4).simplify()
    Piecewise(
        (0, n < 2),
        (2**(n - 3)*n*(n - 1), n < 3),
        (2**(n - 4)*n**2*(n - 1), n < 4),
        (2**n*n*(n - 1)*(n**2 + 19*n + 6)/384, True))
    >>> _.subs(n, 5)
    210
    >>> (eq**5).expand().coeff(x**4)
    210

    If there is no constant term then only certain exponents
    will produce the term of interest (so a Piecewise solution
    is returned):

    >>> unicoeff(eq - 2, 4)
    Piecewise(
        (factorial(n)/2, Eq(n, 2) | Eq(n, 3)),
        (factorial(n)/24, Eq(n, 4)),
        (0, True))
    >>> _.simplify()
    Piecewise(
        (gamma(n + 1)/2, Eq(n, 2) | Eq(n, 3)),
        (1, Eq(n, 4)),
        (0, True))
    >>> [_.subs(n, i) for i in range(1, 6)]
    [0, 1, 3, 1, 0]
    >>> [((eq - 2)**i).expand().coeff(x**4) for i in range(1, 6)]
    [0, 1, 3, 1, 0]

    If there are symbolic coefficients then the symbol of interest
    must be given:

    >>> unicoeff(a + b*x, 3, x).simplify()  # coefficient of x**3 in (a + b*x)**n
    Piecewise((0, n < 3), (a**(n - 3)*b**3*n*(n - 2)*(n - 1)/6, True))

    >>> eq = 1 + x + x**2 + x**4  # there are 2 ways to get x**6 when n = 3
    >>> q = unicoeff(eq, 6)
    >>> all(q.subs(n,i) == (Poly(eq)**i).coeff_monomial(x**6) for i in range(8))
    True
    """
    from collections import defaultdict
    from sympy.abc import n
    if x is not None:
        assert x in eq.free_symbols
    else:
        x = eq.free_symbols
        assert len(x) == 1
        x = x.pop()
    eq = eq.expand()
    # get coefficients of powers of x, e.g. a[2] = coeff of x**2
    # and a[0] = constant term
    a = {}
    for i in Add.make_args(eq):
        c, e = i.as_independent(x, as_Add=False)
        if e == 1:
            a[0] = c
        elif e == x:
            a[1] = c
        else:
            assert e.is_Pow and e.base == x
            a[e.args[1]] = c
    e = sorted(a)
    sp = defaultdict(list)
    for i in partition(e, t, dense=dense):
        si = sum(i)
        if 0 in a:
            i = [0] + i
        sp[si].append(i)
    if not sp:
        return 0
    assert x.name != 'n'
    pieces = []
    if 0 in a:
        m = min(sp)
        pieces.append((0, n < m))
        using = []
        while sp:
            using.extend(sp.pop(m))
            c = 0
            for k in using:
                k[0] = n - sum(k[1:])
                c += mc(n, k)*prod(a[i]**j for i, j in zip(e, k))
            if sp:
                m = min(sp)
                cond = Lt(n, m)
            else:
                cond = True
            pieces.append((c, cond))
    else:
        while sp:
            m = min(sp)
            c = 0
            for k in sp.pop(m):
                c += mc(n, k)*prod(a[i]**j for i, j in zip(e, k))
            pieces.append((c, Eq(n, m)))
        pieces.append((0, True))
    return Piecewise(*pieces)
```
</details>
In the issue [here](https://github.com/sympy/sympy/issues/23665) there is a routine to give the expanded exponentiated polynomial itself (i.e. showing all coefficients).
