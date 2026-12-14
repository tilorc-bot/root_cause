# 8169: Integrate fails on x**3/(exp(x)-1) from 0 to infinity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8169](https://github.com/sympy/sympy/issues/8169) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2014-10-02 |
| **Updated** | 2022-09-18 |

## Body

Hi,

`integrate(x**3/(exp(x)-1), (x,0,sympy.oo))` fails to return an answer.  The exact answer is` pi**4/15`.  This is a well-known integral that arises, e.g., in blackbody radiation:

[http://en.wikipedia.org/wiki/Black-body_radiation#Equations
](http://en.wikipedia.org/wiki/Black-body_radiation#Equations
)
Good luck!
Dave

