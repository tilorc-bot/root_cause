# 23785: Use new scipy stats sampling methods

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23785](https://github.com/sympy/sympy/issues/23785) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2022-07-16 |
| **Updated** | 2023-02-28 |

## Body

There are new methods in scipy for doing sampling of statistical distributions. See the guide at https://docs.scipy.org/doc/scipy/tutorial/stats/sampling.html. There are different methods depending on whether you want a fast setup speed or fast sampling speed. 

We should use this instead of `rvs`. I spoke with @mdhaber and @tupui here at the SciPy conference sprints, and they said we should be using this new API. They are no longer interested in supporting the old API. It does require SciPy 1.8 or newer, but I think that's fine, since it's an optional dependency anyway. 
