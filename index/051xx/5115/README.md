# 5115: Merge the known_fact_* data structures into a single class.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5115](https://github.com/sympy/sympy/issues/5115) |
| **State** | open |
| **Labels** | `Enhancement`, `assumptions`, `imported` |
| **Opened** | 2010-08-12 |
| **Updated** | 2021-11-19 |

## Body

As per discussion on the forum [1], the known_fact_* data structures should be unified into a single class to keep things clear. This will also allow for modification / updating of all of them at once. Multiple forms of known_fact_* were introduced with the branch [2].

[1]: http://groups.google.ca/group/sympy-patches/msg/f007633673043f2e [2]: http://github.com/haz/sympy/tree/soc-final

Original issue for #5115: http://code.google.com/p/sympy/issues/detail?id=2016
Original author: https://code.google.com/u/christian.muise/
Original owner: https://code.google.com/u/christian.muise/

