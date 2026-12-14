# 5428: Should Poly use an algebraic domain by default?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5428](https://github.com/sympy/sympy/issues/5428) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys` |
| **Opened** | 2011-04-30 |
| **Updated** | 2021-11-19 |

## Body

```
In [1]: Poly(t**2 + I, t, domain='ZZ[sqrt(-1)]')
Out[1]: Poly(t**2 + I, t, domain='ZZ[I]')

In [2]: Poly(t**2 + sqrt(2), t)
Out[2]: Poly(t**2 + 2**(1/2), t, domain='EX')

In [3]: Poly(t**2 + I, t)
Out[3]: Poly(t**2 + I, t, domain='EX')

In [4]: Poly(t**2 + I, t, domain='ZZ[sqrt(-1)]')
Out[4]: Poly(t**2 + I, t, domain='ZZ[I]')

In [6]: Poly(t**2 + sqrt(2), t, domain='ZZ[sqrt(2)]')
Out[6]: Poly(t**2 + 2**(1/2), t, domain='ZZ[2**(1/2)]')

I don't know too much about the state of algebraic domains in the polys to know if there is a good reason for this or not, but it seems to me that [2] and [3] should instead return what [4] and [6] return, respectively.  Mateusz, is there a good reason why it uses EX instead of an algebraic domain by default?
```

Original issue for #5428: http://code.google.com/p/sympy/issues/detail?id=2329
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

