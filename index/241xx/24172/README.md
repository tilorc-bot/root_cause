# 24172: Implement and use a lazy dict for constants

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24172](https://github.com/sympy/sympy/issues/24172) |
| **State** | open |
| **Labels** | `Performance` |
| **Opened** | 2022-10-25 |
| **Updated** | 2023-05-18 |

## Body

There are a few places where dictionaries are created to look up constants.

It is probably a bit more efficient to only create these constants when they are required. In that way one can check if the key is there without actually computing the full dict.

https://stackoverflow.com/questions/69947671/lazy-evaluation-of-dict-values

(Not clear what happens with a combination of caching though.)
