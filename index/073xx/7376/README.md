# 7376: powsimp(sqrt(x)/sqrt(y), force=True) does not work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7376](https://github.com/sympy/sympy/issues/7376) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2014-04-06 |
| **Updated** | 2019-11-02 |

## Body

I would expect `powsimp(sqrt(x)/sqrt(y), force=True)` to give `sqrt(x/y)`.

