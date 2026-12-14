# 17644: Returns should be a subheader under parameters in the docstring format

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17644](https://github.com/sympy/sympy/issues/17644) |
| **State** | open |
| **Labels** | `Documentation`, `GSoD` |
| **Opened** | 2019-09-23 |
| **Updated** | 2022-03-13 |

## Body

Right now `Returns` is a separate header in the docstring. But we want to make it so that it can be written as a subheader of `Parameters`, since it gets put there in the final HTML.

This depends on https://github.com/sympy/sympy/issues/17618.

@sympy/gsod 
