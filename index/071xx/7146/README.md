# 7146: Matrix.rank and .rref do not properly support symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7146](https://github.com/sympy/sympy/issues/7146) |
| **State** | open |
| **Labels** | `assumptions`, `matrices` |
| **Opened** | 2013-10-09 |
| **Updated** | 2025-08-07 |

## Body

```
In [1]: a, b, c = symbols('a b c')
In [2]: Matrix( ((a,b),(a,c)) ).rank()
Out[2]: 2
```
This result is correct iff a!=0 and b!=c.  In the case of b==c, the rank is actually 1.  And if a==b==c==0, rank is 0.  No information is known about the values of a, b, and c, so a definitive result is incorrect.

To some extent, the issue lies with the default iszerofunc (which simply checks .is_zero).  It returns None for any possibly-zero value, but .rref treats it the same as False, assuming it to be definitely not zero, thereby giving the highest possible rank for the given values.  Swapping iszerofunc for a function that treats possibly-zero values as True instead gives the lowest possible rank.  So with a little effort, the range of possible ranks can be found, but the conditions for each are still unknown.

I would like to see .rref and .rank return conditional values, like Piecewise or ITE, to properly capture the possibilities in a symbolic matrix.  What do you think of that?
