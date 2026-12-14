# 27725: Should release notes be written in past tense?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27725](https://github.com/sympy/sympy/issues/27725) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-09 |
| **Updated** | 2025-03-09 |

## Body

[From the wiki](https://github.com/sympy/sympy/wiki/Writing-Release-Notes):

> 7. Write release notes entries in the past tense. The entries are intended to be read after the change is already merged into master and part of the release.

However, the following, which is written in the imperative and not past tense, is given as an example of a good release note in the same wiki:
> * core
>    * Make `f(1).is_number` give False, where `f = Function('f')`.
