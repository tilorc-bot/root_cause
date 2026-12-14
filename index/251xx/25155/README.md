# 25155: Move to a different release notes system

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25155](https://github.com/sympy/sympy/issues/25155) |
| **State** | open |
| **Labels** | `Workflow` |
| **Opened** | 2023-05-19 |
| **Updated** | 2024-09-21 |

## Body

We should consider moving from sympy-bot to something that uses GitHub actions for the release notes. The bot is currently having issues https://github.com/sympy/sympy-bot/issues/105, and GitHub actions would be harder to maintain. The main downside is that writing the notes as a file in the repo would be harder, but it might also make people actually write better notes, so that could be a good thing. 
