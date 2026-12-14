# 5409: improper integral and _eval_interval

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5409](https://github.com/sympy/sympy/issues/5409) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2011-04-25 |
| **Updated** | 2021-11-19 |

## Body

```
The following gives the wrong answer:

    h[1] >>> F=1/x/(1-x)
    h[1] >>> f=F.diff(x)
    h[1] >>> integrate(f,x)
    1/x + 1/(1 - x)
    h[2] >>> integrate(f,(x,0,1))
    -oo

partly because _eval_interval is doing the wrong thing:

    h[4] >>> F._eval_interval(x,S(0),S(1))
    -oo

It evaluates F *from the right* at 0 and 1. It should at least evaluate it from within the interval (i.e. from the right at 0 and from the left at 1). If the direction issue had been implemented, it would have at least returned NaN and the doit would know to do something else to evaluate the integral as an improper integral. But I'm not sure what exists at present to handle such cases.

I think it should also watch out for the case where a bounded limit gives and unbounded value and use the limit to double check it in that case, e.g. f(x).subs(x, bounded) -> unbounded should check that the limit of f(x) as x -> bounded.

One approach to calculating this integral would be to do it symbolically in terms of a parameter and then find the limit as that parameter approaches the desired value. But when I try this (with intent of letting d -> 1) it doesn't work because the function is symmetric in the range of 0 to 1 so the value is 0:

    h[1] >>> integrate(f, (x, 1-d, d))
    0


See also issue 4215 .
```

Original issue for #5409: http://code.google.com/p/sympy/issues/detail?id=2310
Original author: https://code.google.com/u/117933771799683895267/
Referenced issues: #4215
Original owner: https://code.google.com/u/117933771799683895267/

