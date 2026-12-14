# 19138: parsing ~False/~True correctly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19138](https://github.com/sympy/sympy/issues/19138) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2020-04-17 |
| **Updated** | 2020-04-19 |

## Body

So i seem to be able to `simplify` expressions using stuff like `~false` and `~true`, but it doesn't work with uppercase `~True` and `~False`. Since this is python, i was a bit confused. Any chance to get this in aswell? Or don't the developers think that this makes sense?
