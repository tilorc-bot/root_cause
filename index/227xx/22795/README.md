# 22795: Taylor_term method not working as expected for multivariate series expansions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22795](https://github.com/sympy/sympy/issues/22795) |
| **State** | open |
| **Labels** | `functions`, `series` |
| **Opened** | 2022-01-05 |
| **Updated** | 2022-06-25 |

## Body

I have been trying to deal with multivariate series expansions recently as there have been 2 -3 issues raised on this aspect not long back .
Those issues involved some basic cases too which we would expect sympy to answer hence I ended up checking some basic stuff too trying to ensure how sympy works for the same . What I could see is that the `taylor_term` method for any `elementary`, `trig`, `miscellanous` etc functions doesn't work as expected for multivariate cases 

```
>>> from sympy import *
>>> t, h = symbols("t, h")
>>> sin(h -t).series(t)
sin(h) - t*cos(h) - t**2*sin(h)/2 + t**3*cos(h)/6 + t**4*sin(h)/24 - t**5*cos(h)/120 + O(t**6)
>>> sin(h -t).taylor_term(2, t)
0
>>> sin(h -t).taylor_term(3, t)
-t**3/6

>>> cos(h + t).series(t)
cos(h) - t*sin(h) - t**2*cos(h)/2 + t**3*sin(h)/6 + t**4*cos(h)/24 - t**5*sin(h)/120 + O(t**6)
>>> cos(h -t).taylor_term(2, t)
-t**2/2
>>> cos(h -t).taylor_term(3, t)
0

>>> exp(t -h).series(t)
exp(-h) + t*exp(-h) + t**2*exp(-h)/2 + t**3*exp(-h)/6 + t**4*exp(-h)/24 + t**5*exp(-h)/120 + O(t**6)
>>> exp(t -h).taylor_term(3, t)
t**3/6
>>> exp(t -h).taylor_term(2, t)
t**2/2

# works fine for an undefined function though
>>> u = Function("u")
>>> (u(h - t).taylor_term(3, t))

    ⎛  3        ⎞│
  3 ⎜ d         ⎟│
-t ⋅⎜────(u(ξ₁))⎟│
    ⎜   3       ⎟│
    ⎝dξ₁        ⎠│ξ₁=h
───────────────────────
           6
```
It ends up returning the taylor term for the the single variate case as per what I can see

