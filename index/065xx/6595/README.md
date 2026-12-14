# 6595: Assumptions known_facts only apply to atomic expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6595](https://github.com/sympy/sympy/issues/6595) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2012-11-07 |
| **Updated** | 2021-11-19 |

## Body

```
Assumptions has a mechanism to allow some predicates to imply others. 

known_facts = { ...
    Implies(Q.lower_triangular, Q.triangular),
    Implies(Q.upper_triangular, Q.triangular),
    ...} 

Which enables successful queries as follows

    In [4]: ask(Q.triangular(X), Q.lower_triangular(X))
    Out[4]: True

Unfortunately this implication does not propagate to larger queries like the following

    In [5]: ask(Q.triangular(X+Y), Q.lower_triangular(X) & Q.lower_triangular(Y))
    <returns None>

Despite the fact that the X+Y bit is handled in a handler

    In [3]: ask(Q.lower_triangular(X+Y), Q.lower_triangular(X) & Q.lower_triangular(Y))
    Out[3]: True
```

Original issue for #6595: http://code.google.com/p/sympy/issues/detail?id=3496
Original author: https://code.google.com/u/109882876523836932473/

