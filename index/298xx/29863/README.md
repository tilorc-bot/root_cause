# 29863: `ask` should not depend on `is_eq`, `is_ge`, etc

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29863](https://github.com/sympy/sympy/issues/29863) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2026-06-10 |
| **Updated** | 2026-06-30 |

## Body

> I think we should prevent the new assumption system from using it or depending on any core relational method.
> 
> I do still think that the assumption system relying on `is_eq`, `is_ge`, etc is problematic. It has the same sort of problem as:
> 
> - https://github.com/sympy/sympy/issues/28129
> 
> Since `is_eq`, `is_ge`, etc both make calls to `ask` and are called by `ask`, this causes recursion which ends up creating many problems such as lots of expensive calls to satask.  

 _Originally posted by @TiloRC in [#29861](https://github.com/sympy/sympy/issues/29861#issuecomment-4674195030)_
