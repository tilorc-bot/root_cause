# 9357: solve() has serious issues when using more equations than variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9357](https://github.com/sympy/sympy/issues/9357) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2015-04-30 |
| **Updated** | 2017-03-25 |

## Body

This is a recurring problem that I've been having when trying to solve systems of quadratics.  If you give the solver too many equations, it often just throws an error, regardless of whether the system has solutions or not.

For example, consider the following system:

````
[
-r9*(4*r9 + 1), 
-r6*(4*r6 + 1), 
-r5**2 - 2*r5*r7 - r7**2, 
r9*(4*r5 + 4*r7 + 4*r9 + 1), 
r6*(4*r5 + 4*r6 + 4*r7 + 1)
]
```

If solve is used on this system, you get

NotImplementedError: no valid subset found

The correct output would be

```[{r9: -1/4, r5: -r7, r6: -1/4},
 {r9: 0, r5: -r7, r6: -1/4},
 {r9: -1/4, r5: -r7, r6: 0},
 {r9: 0, r5: -r7, r6: 0}],
```

which is returned if only the first three equations are used.

