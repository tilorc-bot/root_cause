# 5396: Integral manipulations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5396](https://github.com/sympy/sympy/issues/5396) |
| **State** | open |
| **Labels** | `Enhancement`, `concrete`, `imported`, `integrals` |
| **Opened** | 2011-04-23 |
| **Updated** | 2021-11-19 |

## Body

```
We need methods of Integral to manipulate the Integral.   Some things we could do are:

- Split the Integral as an Add (Integral(f(x) + g(x), x) => Integral(f(x), x) + Integral(g(x), x))
- Split up the Integral using integration by parts (Integral(f(x)*g(x).diff(x), (x, a, b)) => f(b)*g(b) - f(a)*g(a) - Integral(g(x)*f(x).diff(x), (x, a, b))).  See also issue 4493 .
- Split up the Integral by the limits (Integral(f(x), (x, a, c)) => Integral(f(x), (x, a, b)) + Integral(f(x), (x, b, c)))
- Reverse the limits of integration (Integral(f(x), (x, a, b)) => -Integral(f(x), (x, b, a)) or Integral(-f(x), (x, b, a)))
- Reorder multidimensional limits (see issue 5391 ).  This must also consider rewriting the limits in the case where outer integration variables are in the inner limits.
- Combine any of the above "split" rules.

All of these should work correctly with multidimensional integrals, and with both definite and indefinite integrals (where applicable).

Can anyone think of any others?
```

Original issue for #5396: http://code.google.com/p/sympy/issues/detail?id=2297
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #4493, #5391
Original owner: https://code.google.com/u/asmeurer@gmail.com/

