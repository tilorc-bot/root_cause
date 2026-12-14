# 11568: Fixes to diff to allow things like A[i].diff(A[j]) to return KroneckerDelta(i, j)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11568](https://github.com/sympy/sympy/issues/11568) |
| **State** | open |
| **Labels** | `core`, `matrices.expressions` |
| **Opened** | 2016-08-31 |
| **Updated** | 2018-10-02 |

## Body

See the discussions at https://github.com/sympy/sympy/pull/10594 (and also going further back, at https://github.com/sympy/sympy/pull/7437, https://github.com/sympy/sympy/issues/7421, and https://groups.google.com/forum/#!msg/sympy/wpmhMPuS8wE/eq-m6Q5hMCkJ).

I think we should do the following:
- [x] <strike>Add new API for expressions to tell if another, _diff_wrt expression is contained in it for the purposes of differentiation. The default implementation would use `has` (or should it be `free_symbols`?).</strike> Remove the `has`/`free_symbols` derivative=0 short circuit if a non-Symbol _diff_wrt expression is used.
- [ ] Make the differentiation algorithm use _diff_wrt instead of is_Symbol checks. IIRC it gets away with symbol checks because it just replaces diff_wrt expressions with dummy symbols, but that sort of thing doesn't work in general (although I think it's what lead to the idea behind this PR). 
- [x] Remove the hacks in diff around Indexed. Indexed (and similarly MatrixElement) should be able to get the behavior they want by implementing the API method from point 1 and setting themselves as `_diff_wrt = True`. (see https://github.com/sympy/sympy/pull/11144 and specifically [this code](https://github.com/Upabjojr/sympy/blob/524043875ff55c7973f7b9e42bd0e3d37b0fb447/sympy/core/function.py#L1108))

Some somewhat related issues:

https://github.com/sympy/sympy/issues/10150
https://github.com/sympy/sympy/issues/7027
https://github.com/sympy/sympy/issues/5858

