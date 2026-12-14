# 17893: implement frobenius_number

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17893](https://github.com/sympy/sympy/issues/17893) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2019-11-13 |
| **Updated** | 2025-02-27 |

## Body

A function that may be of interest to the ntheory module is the Frobenius number calculation: the largest number that cannot be made from a linear combination of a set of positive numbers.

```python
def frobenius_number(*a):
    """
    Return the first number past which all numbers divisible by
    the gcd of the numbers can be made from non-negative multiples
    of positive integers in `a`; also report the gcd of the numbers.

    >>> frobenius_number(6,9,20)
    (43, 1)

    Any number larger than 43 can be created from combinations
    of 6, 9 and 20.

    >>> frobenius_number(20, 44)
    (159, 4)

    Starting at 160, all multiples of 4 can be made from
    combinations of 20 and 44.
    """

    from sympy import igcd

    # modified Bocker-Liptak implementation from https://brg.a2hosted.com/?page_id=563

    def __residue_table(a):
        from collections import defaultdict
        n = defaultdict(None)
        n[0] = 0
        for i in range(1, len(a)):
            d = igcd(a[0], a[i])
            for r in range(d):
                try: nn = min(n.get(q) for q in range(r, a[0], d) if q in n)
                except ValueError: continue  # e.g. a = 2,4,5 or 4,6,7
                for _ in range(a[0] // d):
                    nn += a[i]
                    p = nn % a[0]
                    if n.get(p) is not None:
                        nn = min(nn, n[p])
                    n[p] = nn
        return n

    a = [i for i in a if i]
    if len(a) == 0 or any(i < 0 for i in a):
        raise ValueError
    if len(a) == 1:
        return -(a[0] - 1)
    g = igcd(*a)
    if g != 1:
        n = frobenius_number(*[i // g for i in a])[0]
        return g * (n + 1) - 1, g
    a = sorted(a)
    return max(__residue_table(a).values()) - a[0], 1

g=lambda *x:frobenius_number(*x)

for i in range(1000):
 while 1:
  t=[randint(2,200) for i in range(3)]
  if igcd(*t)==1:break
 a, b, c = sorted(t)
 n = g(a,b,c)[0]
 assert all(make(t,i) for i in range(n+1,n+a+1))
 assert not all(make(t,i) for i in range(n,n-a-1,-1))
```

Reporting the result for the case when gcd is not 1 is non-standard.

More about this can be found on the [wiki page ](https://en.wikipedia.org/wiki/Coin_problem)and this [paper](https://arxiv.org/pdf/math/0305420.pdf).

My interpretation (rough draft) of the Davison/Greenberg method for 3 pairwise-prime numbers is:
```python
def fdav(a,b,c):
    """For pairwise-prime a,b and c, return the largest number n
    that cannot be made from positive multiples of a,b,c using
    the Greenberg/Davison method. Note: n - a - b - c is the
    Frobenius number of a,b,c.

    See https://etd.auburn.edu/bitstream/handle/10415/273/TRIMM_JANET_47.pdf?sequence=1
    """
    from sympy import Rational, Symbol, igcd, mod_inverse
    if igcd(a, b) - 1 or igcd(a, c) - 1 or igcd(b, c) - 1:
        return  # return Johnson result
    def ia_b__c(a,b,c):
        """return first smallest multiple of a that is b mod c"""
        # find smallest nonneg i such that i*a == b mod c
        return (b + c*((-b*mod_inverse(c, a)) % a))//a
    s = ia_b__c(b,c,a)
    #        0         1           2      3
    ar = [(None, a), (a, s)]  # (a1,r1)(a2,r2)
    while 1:
        r0, r1 = ar[-2][1], ar[-1][1]
        ar.append(divmod(r0, r1))
        if ar[-1][1] == 0:
            break
    a1 = ar[2][0]
    #   0    1   2
    #           q1
    q=[None, 1, a1]
    for i in range(3, len(ar)):
        q.append(ar[i][0]*q[-1] + q[-2])
    cb = Rational(c, b)
    for k2 in range(3, len(ar), 2):
        ai, ri = ar[k2]
        qi = q[k2]
        aj, rj = ar[k2 - 2]
        qj = q[k2 - 2]
        if Rational(ri, qi) < cb < Rational(rj, qj):
            hi = ai
            lo = 1
            aii, rii = ar[k2 - 1]
            qii = q[k2 - 1]
            phi = lambda t: (rj - t*rii)/(qj + t*qii)
            z = lambda t: phi(t) - cb
            z1 = z(lo)
            z2 = z(hi)
            if z1 < 0:
                t = lo
            else:
                while hi - lo > 1:
                    ti = (hi + lo)//2
                    zi = z(ti)
                    if zi*z1 >= 0:
                        lo = ti
                    else:
                        hi = ti
                if z(hi) < 0:
                    t = lo
                else:
                    assert z(lo) >= 0
                    t = hi
            if not phi(t)<c/b<phi(t-1):
                t += 1 # XXX fix bisection routine
            assert phi(t)<c/b<phi(t-1)
            break
    xp = rj - (t - 1)*rii
    ypp = qj + t*qii
    return max(b*xp + c*qii, c*ypp + b*rii)
```
