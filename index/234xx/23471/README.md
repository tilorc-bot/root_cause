# 23471: Disabling branch creation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23471](https://github.com/sympy/sympy/issues/23471) |
| **State** | open |
| **Labels** | `Workflow` |
| **Opened** | 2022-05-06 |
| **Updated** | 2022-05-13 |

## Body

It looks like GitHub has finally implemented a feature that I've wanted forever, which is the ability to block the creation of branches. https://github.blog/changelog/2022-05-05-block-creation-of-branches-that-have-matching-names/

Are there any objections to enabling this feature on SymPy? It would mean that you would no longer be able to push up branches. I'm hoping it wouldn't mess with the release process (I don't know if more specific rules override less specific ones). 

Occasionally it is necessary to push up a branch to the main repo for technical reasons, such as when testing CI, but we can make special exceptions for this when they happen. In general, the branches on sympy/sympy are things that people either pushed up accidentally, or got created automatically by a PR revert (I don't know how that works if you enable this feature). https://github.com/sympy/sympy/branches
