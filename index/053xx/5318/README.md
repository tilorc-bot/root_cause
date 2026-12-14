# 5318: Arbitrary constants in indefinite integration

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5318](https://github.com/sympy/sympy/issues/5318) |
| **State** | open |
| **Labels** | `Enhancement`, `Needs Better Patch`, `imported`, `integrals` |
| **Opened** | 2011-03-20 |
| **Updated** | 2026-10-21 |

## Body

```
This is related Issue 1336 and Issue 1941 .
These two issues are related to the solution of ODE but this one is related to the final answer of indefinite integrals
At the present sympy returns the following results.

    In [19]: integrate(1,x)
    Out[19]: x

But in more mathematical way it should be in following way -

    In [20]: integrate(1,x)
    Out[20]: c + x


And in more general cases -

    In [21]: integrate(1*y,x)
    Out[21]: f(y) + x*y
            where f(y) is arbitrary function of y.

I am working in simplified case but I have no idea how to extract information about the function f i.e. whether it is function of two or more variable.

Can anyone guide me on this?
```

Original issue for #5318: http://code.google.com/p/sympy/issues/detail?id=2219
Original author: https://code.google.com/u/113469880675233906987/
Original owner: https://code.google.com/u/113469880675233906987/

