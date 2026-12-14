# 14605: Unnecessary abs() from solve()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14605](https://github.com/sympy/sympy/issues/14605) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2018-04-05 |
| **Updated** | 2020-03-08 |

## Body

```
>>> solve(Eq((-cos(p))**2 + y1**2, 1), y1)
[-Abs(sin(p)), Abs(sin(p))]
```

Since both positive and negative solutions are present, the solution could just be `[-sin(p), sin(p)]`. 

This was originally reported here https://gist.github.com/mzucker/c63714cb2e84a0fd429ef6d58e0a349d.

It looks like the problem is that the [sqrt heuristic in polyroots](https://github.com/sympy/sympy/blob/7ca6f7a74d8fa345e259d4ecd4fec0c9d7106c2d/sympy/polys/polyroots.py#L59) recieves `-(cos(p) - 1)*(cos(p) + 1)`, which it doesn't recognize as a square. I don't know if there is an easy way to fix this. It would probably be better to post process the roots after solve is finished to remove this sort of thing, as, for instance in this case, it can only really be detected after simplification. 
