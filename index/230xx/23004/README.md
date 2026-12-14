# 23004: Internal import ordering in `concrete`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23004](https://github.com/sympy/sympy/issues/23004) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2022-02-03 |
| **Updated** | 2023-07-03 |

## Body

The SymPy import ordering is a mess. To try to make it slightly better, I am aiming at defining a hierarchy among the submodules and within each submodule. 

Starting with concrete, this is the current ordering:
![image](https://user-images.githubusercontent.com/8114497/152259627-0028ff32-e1ca-4433-a529-2896bc343cd4.png)

A solid line means that file is imported at top level from the other file (e.g summations imports from gosper). A dashed line means the same, but on function/method level.

I think this one makes sense, but any suggestions for changes (summations and products are not obvious)?
