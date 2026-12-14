# 11759: The use of sets in solveset makes it very clumsy to get a dictionary of solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11759](https://github.com/sympy/sympy/issues/11759) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2016-10-23 |
| **Updated** | 2019-12-11 |

## Body

An extremely common use of `solve` is to solve a system of equations and then substitute the results back into the original expressions. Here is an example of how one has to create the dictionary for subs from a linsolve result:

``` python
reactions = dict(zip([R1, R2], linsolve([eq1, eq2], (R1, R2)).args[0]))
```

A dictionary comprehension can also be used. Why isn't there an option to return a dictionary? For an end user this API is not very pleasant to use. In general returning sets is always cumbersome for the user. And in this case a set of ordered tuples is returned. Even odder.

