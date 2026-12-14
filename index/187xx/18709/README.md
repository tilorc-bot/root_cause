# 18709: Refactor matrix creation 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18709](https://github.com/sympy/sympy/issues/18709) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2020-02-22 |
| **Updated** | 2020-02-22 |

## Body

I see there are hundreds of lines in `_handle_matrix_creation` and I've also noticed some slowdowns and inconsistencies in #16723.
I guess things had got too much complicated after people had added block matrix comprehensions.

This can be a complicated patch to work, but I'd appreciate any help if anyone can succeed 
#16723
