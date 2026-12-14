# 14387: Tutorial on limits creates impression that they are two-sided by default

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14387](https://github.com/sympy/sympy/issues/14387) |
| **State** | open |
| **Labels** | `Documentation`, `series` |
| **Opened** | 2018-03-04 |
| **Updated** | 2019-02-26 |

## Body

The [tutorial on limits](http://docs.sympy.org/dev/tutorial/calculus.html#limits) claims that `limit(f(x), x, x0)` will evaluate the limit $\limit_{x\to x_0} f(x)$. As a user familiar with mathematical notation for limits, after reading the tutorial I was under impression that `limit` took complex limits when x0 was complex, and two-sided when x0 was real,   

This misdirection is further emphasized by 

> To evaluate a limit at one side only, pass '+' or '-' as a third argument to limit.

which implies that one-sided evaluation wasn't happening without that argument. 

How to correct this? I don't think we should use `dir="+-"` by default, because it doubles the computation time which is usually unnecessary.  Perhaps stating that the limits are one-sided by default (from the right, except at oo), and that `dir="+-"`  can be used to get two-sided limit would be enough. 
