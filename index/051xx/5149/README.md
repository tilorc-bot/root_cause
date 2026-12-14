# 5149: factoring of powers with Rational bases and hidden positive bases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5149](https://github.com/sympy/sympy/issues/5149) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys` |
| **Opened** | 2010-09-07 |
| **Updated** | 2021-11-19 |

## Body

Here are two situations that polys11 doesn't handle yet:
```
factor(2**x+4**x) -X-> 2**x*(1 + 2**x)

factor(sqrt(1-x**2) + sqrt(1-x)) -X-> sqrt(1-x)*(sqrt(1+x) + 1)
```
I grepped through polys and didn't find usage of powsimp there. I have written a powdenest function that will convert `4**x -> 2**(2*x)` and intend to have powsimp use that. Do you use much/anything outside of polys to do polys work?

As for the second example, it occurred to me that whenever you have a positive factor it can be removed from the sqrt. For those two factors one of them will always be positive or zero so they can always be split apart, right? At least if x is real...I'm not sure if x is complex.

Original issue for #5149: http://code.google.com/p/sympy/issues/detail?id=2050
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

