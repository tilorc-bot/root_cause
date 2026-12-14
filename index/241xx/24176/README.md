# 24176: Rewrite trigonometric functions to more general functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24176](https://github.com/sympy/sympy/issues/24176) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2022-10-25 |
| **Updated** | 2024-01-14 |

## Body

It is possible to rewrite trigonometric functions to a bunch of other, more general functions that SymPy currently cannot do. See e.g. for cos

https://functions.wolfram.com/ElementaryFunctions/Cos/26/

It may be useful to be able to add rewrites for (some of) those. However, note that e.g.  `mathieuc` will automatically evaluate back to `cos`, so it may not always be worthwhile. (Of course one can avoid that by skipping evaluation, but any like that should at least have less priority).

Also note #23760. It may be good to actually check that the rewrites are correct (and correctly entered).

I mark this as "Easy to fix" as the knowledge of SymPy required is rather limited. However, a good bit of stamina is required to add rewrites. I suggest going for one rewrite at a time, so if you start by introducing rewrites to, say, `hyper`, implement rewrites to `hyper` for all trig-functions possible rather than implement all rewrite from, say, `cos`.
