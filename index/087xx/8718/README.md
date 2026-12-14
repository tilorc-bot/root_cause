# 8718: speed up rsolve() for linrecs of degree 2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8718](https://github.com/sympy/sympy/issues/8718) |
| **State** | open |
| **Labels** | `solvers.rsolve` |
| **Opened** | 2014-12-31 |
| **Updated** | 2020-11-15 |

## Body

Things like this take some hundreds of ms using the general rsolve algorithm:

```
In [4]: eq=a(n+1)+a(n+2)-a(n)
In [6]: rsolve(eq, a(n), { a(0):0, a(1):1 }
```

but there is a quick formula for linear recurrences of degree 2, see https://gist.github.com/rwst/8525436

