# 5840: Smart wrapping of pretty printed expresions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5840](https://github.com/sympy/sympy/issues/5840) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `printing` |
| **Opened** | 2011-10-18 |
| **Updated** | 2021-11-19 |

## Body

```
Right now, we don't do any smart wrapping of pretty printed expressions.  So you get stuff like:

In [13]: l = var('longvariablename')
In [14]: l**2  + l + 1 + + sqrt(l + cos(l) + l**2 + 100) + l/(1 + l - sin(l)) + 10000000
000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
Out[14]: 

                2                                    longvariablename         
longvariablename  + longvariablename + ───────────────────────────────────────
                                       longvariablename - sin(longvariablename

           ___________________________________________________________________
          ╱                 2                                                 
───── + ╲╱  longvariablename  + longvariablename + cos(longvariablename) + 100
) + 1                                                                         

_                                                                             

  + 10000000000000000000000000000000000000000000000000000000000000000000000000




000000000000000000000000000000000000000000000000000000000000000000000000000000




000000000000001


Notice how the fraction, long variable names, and square root are just continued across the line.  The printer should be smart and try to break these things across multiple lines.
```

Original issue for #5840: http://code.google.com/p/sympy/issues/detail?id=2741
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

