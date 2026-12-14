# 6057: Implement asymptotic series expansions in error_functions.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6057](https://github.com/sympy/sympy/issues/6057) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `series` |
| **Opened** | 2012-01-04 |
| **Updated** | 2021-11-19 |

## Body

```
Series expansions about finite points work for the trigonometric integrals Si, Ci, etc. They are not implemented/tested for exponential integrals E1, Ei, expint. It would be necessary to figure out where reasonable series expansions exist and see if sympy produces them; if not why not. This should not be hard.

Additionally, for limits we need to implement asymptotic series (that is, "series expansions around infinity") and, in cases where there are essential singularities at infinity, helpers which expose these in terms of exponential functions (c/f the rewrite_as_tractable implementation in gammazeta.py). This might be somewhat harder.
```

Original issue for #6057: http://code.google.com/p/sympy/issues/detail?id=2958
Original author: https://code.google.com/u/104531927090589914088/
Original owner: https://code.google.com/u/107490137238222069432/

