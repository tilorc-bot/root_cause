# 10288: The slow subs method is used frequently in the codebase where only xreplace is needed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10288](https://github.com/sympy/sympy/issues/10288) |
| **State** | open |
| **Labels** | `Performance`, `core` |
| **Opened** | 2015-12-18 |
| **Updated** | 2019-03-20 |

## Body

`subs` has extra mathematical knowledge which makes it cleverer but _significantly_ slower than `xreplace`. If one is just replacing a subexpression one knows is exactly matched one doesn't need `subs`, yet often it seems to be used anyway.

This isn't a minor nitpick: whenever `subs` is called in my programs I find on profiling a significant amount of time ends up spent there (admittedly `fastcache` makes the difference between subs and xreplace go from ~100x to only ~10x, but that's still significant), and this is the reason I submitted #10281. I think a cull of `subs` would significantly speed up SymPy for some applications.

The problem is to an outsider it's not always clear whether `subs` is being used because it is actually needed, or by mistake -- e.g are all the `subs` in `trigsimp.py` called after an `expr.match` really necessary?

