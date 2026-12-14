# 18869: Put back the matrix docstrings to the original file

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18869](https://github.com/sympy/sympy/issues/18869) |
| **State** | open |
| **Labels** | `Documentation`, `Workflow` |
| **Opened** | 2020-03-15 |
| **Updated** | 2020-03-27 |

## Body

I see they are put into each private functions in separate files, and being copied like `foo.__doc__ = bar.__doc__` after the last refactory of @Pristine-Cat 

But I see that the doc workflow had become worse after that because sphinx is not detecting any changes from the edits in the files and not making the build incrementally.

I think that the docstrings should be put back to `matrices.py`.
For private methods, I don't think that the docs have to be managed there.

It can be a sphinx issue, but they may have different idea behind making the incremental build.
