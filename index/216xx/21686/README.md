# 21686: Is it always good to evaluate cosine?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21686](https://github.com/sympy/sympy/issues/21686) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2021-06-29 |
| **Updated** | 2021-07-10 |

## Body

`cos(13pi/60)` returns very long expression, involving many sqrt. This takes much time for manipulation.
Maybe, it is good to leave it unevaluated and just call `rewrite(sqrt)`?
