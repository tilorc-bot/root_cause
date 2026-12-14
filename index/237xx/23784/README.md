# 23784: Failed docs preview actions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23784](https://github.com/sympy/sympy/issues/23784) |
| **State** | open |
| **Labels** | `CI`, `Documentation` |
| **Opened** | 2022-07-16 |
| **Updated** | 2022-09-14 |

## Body

The actions queue is full of failed docs preview runs like this:
https://github.com/sympy/sympy/actions/runs/2682409834

I think that the trigger for the docs preview is too sensitive:
https://github.com/sympy/sympy/blob/64405a4fcb9010c95617c5e8d97aa0c142e895b9/.github/workflows/docs-preview.yml#L2
