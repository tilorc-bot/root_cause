# 6098: expand(trig=True) could process Floats

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6098](https://github.com/sympy/sympy/issues/6098) |
| **State** | open |
| **Labels** | `Bug`, `Needs Decision`, `imported`, `simplify` |
| **Opened** | 2012-01-14 |
| **Updated** | 2015-04-17 |

## Body

```
The following is unchanged

>>> sin(2.*x).expand(trig=True)
sin(2.0*x)

while the Integer variant is changed

>>> sin(2*x).expand(trig=True)
2*sin(x)*cos(x)

Is there a reason not to return `2.0*sin(x)*cos(x)`?

The same sort of thing applies to 

>>> cos(2.0*x).expand(trig=True)
cos(2.0*x)

which, for the Integer variant, gives

>>> cos(2*x).expand(trig=True)
2*cos(x)**2 - 1


This stems from looking only for Rationals in trigonometric's _eval_expand_trig routines.
```

Original issue for #6098: http://code.google.com/p/sympy/issues/detail?id=2999
Original author: https://code.google.com/u/117933771799683895267/

