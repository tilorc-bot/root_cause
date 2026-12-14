# 29907: BUG/ENH: crv.py: compute_density domain is too restrictive

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29907](https://github.com/sympy/sympy/issues/29907) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-06-17 |
| **Updated** | 2026-06-17 |

## Body

https://github.com/sympy/sympy/blob/79da146e5ad8553c90669147e49dca7ad34861c6/sympy/stats/crv.py#L527-L542

A slightest change in `gs` raises `ValueError`, which is not ideal. 
This was discovered in https://github.com/sympy/sympy/pull/29677, in which there is a test failing  with `gs` as an `ImageSet`

```Python
# gh pr checkout 29677
x = Normal('x', 0, 1)
density(exp(x**2))
```

I think the way the transformations are handed should be changed, I don't have a clear change for this yet.
