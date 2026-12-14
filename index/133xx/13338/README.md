# 13338: Very large Polynomials multiplication

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13338](https://github.com/sympy/sympy/issues/13338) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2017-09-23 |
| **Updated** | 2019-02-28 |

## Body

I need to multiply 2 very large multivariate polynomials P and Q.

They have 16 variables x1,...x16 and around 2^30 monoms.

We can write P = sum(i=0..2^32 pi.x1^di1.x2^di2...x16^di16

All the coefficients pi are less than 64.
All the powers dij are less than 32.


The naive polynomial multiplication would do this in O(n^2) which would clearly be difficult to achieve without large computation resources.

While using the FFT trick, it can be done in O(n.log(n)) which makes the problem tractable and an almost standard PC.
I tried to use sympy for this but the polynomial definition would take forever...

Would you have an idea on how I could tacle this problem ?

Thanks
