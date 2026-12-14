# 12646: Evaluating integrals unable to convert expression to float

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12646](https://github.com/sympy/sympy/issues/12646) |
| **State** | open |
| **Labels** | `core.evalf`, `integrals` |
| **Opened** | 2017-05-16 |
| **Updated** | 2019-03-08 |

## Body

 I am trying to compute a 2D integral of a function f that has no primitive, I have used Integral(f,(Tita1, 0, pi/2).(Tita2,0,pi/2)), because I wanted to be able to define it and operate with it before evaluating it. 

The problem is that when I try to use .evalf(), it won't give me a float number, just an expression of the integral divided in several sums of the same integral within different intervals.  This keeps happening for different expressions and I do not know why, it seems evalf() is not working for integrals.

How could I fix it?

In fact, I think the issue is that in general I can't convert an Integral expression to float, it just doesn't try to evaluate them numerically. Furthermore, plot(F(x),(x,0,10)) won't work, due to the same problem, where F is a function that includes several integrals and x remains free.

Thanks in advance
