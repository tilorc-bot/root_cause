# 5391: Add functionality to Integrals to switch limit order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5391](https://github.com/sympy/sympy/issues/5391) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2011-04-22 |
| **Updated** | 2021-11-19 |

## Body

```
This is just something I remember doing back in basic calc classes:

Integral(f(x), (x, 0, y), (y, 0, 1) ) is the same thing as
Integral(f(x), (y, x, 1), (x, 0, 1) )
which integrates into Integral((1-x)*f(x), (x, 0, 1))

Currently:
In [ ]: integrate(f(x), (x, 0, y), (y, 0, 1))
Out[ ]: Integral(f(x), (x, 0, y), (y, 0, 1))

In [ ]: integrate(f(x), (y, x, 1), (x, 0, 1))
Out[ ]: Integral((1 - x)*f(x), (x, 0, 1))

So, basically we could add a method that takes new limit order as input (or something)
and recalculates the limits of each variable as necessary.

Though, sometimes re-evaluating limits is kind of ugly. For something like

Integral(f(x), (x,y, y+1), (y, 0, 2))

to be switched around it takes

Integral(f(x), (y, 0, x), (x, 0, 1)) + Integral(f(x), (y, x-1, x), (x,1, 2)) + Integral(f(x), (y, x-1, 2), (x, 2, 3))

because the equations defining the limits of integration change
depending on the value of x.

Is this an enhancement worth implementing?
```

Original issue for #5391: http://code.google.com/p/sympy/issues/detail?id=2292
Original author: https://code.google.com/u/112371179790197350177/

