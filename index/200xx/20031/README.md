# 20031: Issues with Geometric random variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20031](https://github.com/sympy/sympy/issues/20031) |
| **State** | open |
| **Labels** | `Easy to Fix`, `stats` |
| **Opened** | 2020-09-01 |
| **Updated** | 2026-12-08 |

## Body

I have noticed the following issues with Geometric random variables.

The first issue is as follows:

I can tell that Geometric begins the distribution at 1. (I am aware that there are several conventions for the geometric distribution in the literature; for example, another convention is whether a geometric r.v. is the number of failures before success or vice versa.)  However, Geometric doesn't restrict its domain to integers (since Geometric is documented as _discrete_), and neither is the domain restricted to values that are 1 or greater.

As a result, the following unusual values occur with `density` for a Geometric random variable:

```
In [38]: g=Geometric("G",p=S(1)/4)

In [39]: density(g)(0)
Out[39]: 1/3

In [40]: density(g)(-1)
Out[40]: 4/9

In [41]: density(g)(-2)
Out[41]: 
16
──
27

In [42]: density(g)(0.5)
Out[42]: 0.288675134594813

In [43]: density(g)(S(1)/2)
Out[43]: 
√3
──
6 

In [44]: density(g)(S(3)/2)
Out[44]: 
√3
──
8 

```

For all these, the value of the "density function" (more properly, mass function) should be 0, since the geometric value should be limited to integers 1 or greater if it's intended to be discrete and have the mass function given in the documentation.

There may be other issues with Geometric random variables, but this is the one I have noticed.

A second issue is as follows:  Note that the first two probabilities are nonzero, yet the third is somehow zero even though that is obviously not the case.

```
g1=Geometric("A",p=S(3)/4)
g2=Geometric("B",p=S(3)/4)

In [294]: P(Eq(g1-1,0))
Out[294]: 3/4

In [295]: P(Eq(g2-1,0))
Out[295]: 3/4

In [296]: P(Eq((g1-1)+(g2-1),0))
Out[296]: 0
```

