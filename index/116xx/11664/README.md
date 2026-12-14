# 11664: Solveset: Normalize output format

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11664](https://github.com/sympy/sympy/issues/11664) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2016-09-26 |
| **Updated** | 2019-03-13 |

## Body

As i know your intentions its in some future replace the actual solve with solveset, only remember the actual solveset output have two formats, first when we have a normal solution:

```
>>> solveset(Eq(x,1), x)
{1}
>>> solveset(Eq(x**3+x,1), x)
{-1/(3*(1/2 + sqrt(93)/18)**(1/3)) + (1/2 + sqrt(93)/18)**(1/3), -(1/2 + sqrt(93)/18)**(1/3)/2 + 1/(6*(1/2 + sqrt(93)/18)**(1/3)) + I*(sqrt(3)/(6*(1/2 + sqrt(93)/18)**(1/3)) + sqrt(3)*(1/2 + sqrt(93)/18)**(1/3)/2), -(1/2 + sqrt(93)/18)**(1/3)/2 + 1/(6*(1/2 + sqrt(93)/18)**(1/3)) + I*(-sqrt(3)*(1/2 + sqrt(93)/18)**(1/3)/2 - sqrt(3)/(6*(1/2 + sqrt(93)/18)**(1/3)))}
```

the second when we have a conditionalset:

```
>>> solveset(x/y>1, x, domain=S.Reals)
ConditionSet(x, x/y > 1, (-oo, oo))
```

The problem is the outputs don't match, and if we need use the value we need start re-format the output for can eval an expression, so it would be ideal return the output already formatted (for subs format):

```
>>> solve(f, x, ....)
{x: sol}
>>> solve(f, x, ....)
[{x: sol1} {x: sol2}]

>>> solveset(x/y>1, x, domain=S.Reals)
{x: ConditionSet(x, x/y > 1, (-oo, oo))}
```

Thx. Cya.

