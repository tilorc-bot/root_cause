# 11502: Discrete logarithms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11502](https://github.com/sympy/sympy/issues/11502) |
| **State** | open |
| **Labels** | `ntheory`, `polys` |
| **Opened** | 2016-08-11 |
| **Updated** | 2019-03-13 |

## Body

Unless I'm missing something, it seems SymPy doesn't offer any way to compute discrete logarithms (i.e. generalized multiplicative order), only the multiplicative order.

For instance, Mathematica does it via `MultiplicativeOrder[k,n,{r1,r2,…}]`.
http://reference.wolfram.com/language/ref/MultiplicativeOrder.html

What I would like to achieve in SymPy is something like:

``` python
>>> from sympy.ntheory import discrete_log
>>> discrete_log(65537, 3**10, 3)
10
```

and ultimately

``` python
>>> from sympy.polys.domains import GF
>>> GF(65537).log(3**10, 3)
10
>>> a = GF(65537)(3**11)
>>> a.log(3)
11
```

If not mistaken, I think this is what Sage implements natively in addition to use bindings to PARI/GP:
- Trial multiplication
- Shank's baby-step giant-step
- Pohlig-Hellman algorithm
- Pollard's rho algorithm (for logarithm)

These underlying algorithms would be chosen depending on the input (e.g. subgroup order size, prime order or not, etc). 

Before pushing any code, I would like your feedback.

Should SymPy implement this too?

Thanks.

