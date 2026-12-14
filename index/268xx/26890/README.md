# 26890: Required checks on GitHub Actions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26890](https://github.com/sympy/sympy/issues/26890) |
| **State** | open |
| **Labels** | `CI` |
| **Opened** | 2024-07-31 |
| **Updated** | 2024-08-23 |

## Body

Quite a few of the checks on GitHub Actions are no longer set as "required" for merging a PR, including the actual tests and doctests. 

I'm sure this was a mistake. I know some of the checks are supposed to not be required because they can fail a lot with unrelated failures (like the numpy nightly build that is currently failing), but I'm not completely sure which ones, which is why I haven't fixed this myself. 
