# 17618: Subheaders in docstrings

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17618](https://github.com/sympy/sympy/issues/17618) |
| **State** | open |
| **Labels** | `Documentation`, `GSoD` |
| **Opened** | 2019-09-16 |
| **Updated** | 2020-03-23 |

## Body

Right now, you can't have subheaders in docstrings. If you do something like 

```
"""
Header
======

stuff

Subheader
---------

stuff

```

It renders both Header and Subheader the same. 

This is also related to https://github.com/sympy/sympy/issues/17599

CC @sympy/gsod 
