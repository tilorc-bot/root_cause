# 5727: Pretty print RootSum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5727](https://github.com/sympy/sympy/issues/5727) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `polys`, `printing` |
| **Opened** | 2011-08-09 |
| **Updated** | 2021-11-19 |

## Body

```
Maple prints its equivalent of RootSum objects as a summation.  Here is an example with the ASCII printer:

> integrate(1/(x**5 + x + 1), x);
                                                        / -----                2            \                                                     1/2
                                                        |  \     (5 - 4 _R + _R ) ln(x - _R)|            2                  1/2        (2 x + 1) 3
                                                    1/7 |   )    ---------------------------| - 1/14 ln(x  + x + 1) + 5/21 3    arctan(--------------)
                                                        |  /                2               |                                                3
                                                        | -----         3 _R  - 2 _R        |
                                                        \_R = %1                            /

                                                                                                       3     2
                                                                                        %1 := RootOf(_Z  - _Z  + 1)

I think we should do this too.  Print it as a summation, with the lower index as _i = RootOf, or even better, write it as _x | _x**3 - _x + 1 = 0.  This is the mathematical notation.  For example, see the equation at the bottom of the page just above the algorithm box on page 54 of Bronstein's book ( http://books.google.com/books?id=8SAaSd89sSkC&lpg=PA49&pg=PA52#v=onepage&q&f=false ).

This would make RootSums way easier to read.
```

Original issue for #5727: http://code.google.com/p/sympy/issues/detail?id=2628
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

