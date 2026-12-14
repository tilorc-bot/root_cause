# 6909: Wrong limit of expression equivalent to zeta(2*k)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6909](https://github.com/sympy/sympy/issues/6909) |
| **State** | open |
| **Labels** | `Bug`, `Wrong Result`, `imported`, `series` |
| **Opened** | 2013-05-08 |
| **Updated** | 2021-11-19 |

## Body

```
According to https://en.wikipedia.org/wiki/Riemann_zeta_function#Specific_values zeta(2*k) == (-1)**(k+1)*bernoulli(2*k) *(2* pi)**(2*k)/(2 * factorial(2*k))

and

limit(zeta(k), k, oo) == 1

which SymPy computes correctly. However, it gives 0 for the following limit, which should be equivalent to the limit of the zeta function (it should be 1)

limit((-1)**(k+1)*bernoulli(2*k) *(2* pi)**(2*k)/(2 * factorial(2*k)), k, oo)

SymPy does give 1 when evaluating for large values of k:

((-1)**(k+1)*bernoulli(2*k) *(2* pi)**(2*k)/(2 * factorial(2*k))).subs({k: 10000}).evalf()
```

Original issue for #6909: http://code.google.com/p/sympy/issues/detail?id=3810
Original author: https://code.google.com/u/111461499536629158271/

