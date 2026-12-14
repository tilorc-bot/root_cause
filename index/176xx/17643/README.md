# 17643: Checks for required sections in docstrings

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17643](https://github.com/sympy/sympy/issues/17643) |
| **State** | open |
| **Labels** | `Documentation`, `GSoD` |
| **Opened** | 2019-09-23 |
| **Updated** | 2022-03-13 |

## Body

In the guide @lglattly is working on, the "purpose" and "examples" sections will be required in all docstrings ("purpose" is just the first sentence at the top of the docstring, which doesn't have an explicit header). We need a check for the tests that makes sure every docstring has this, so that we can enforce it in pull requests. 

CC @sympy/gsod 
