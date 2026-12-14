# 17181: Add sympy/__main__.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17181](https://github.com/sympy/sympy/issues/17181) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2019-07-12 |
| **Updated** | 2019-07-13 |

## Body

It should call isympy. This will make `python -m sympy` work. 

The one problem is that currently isympy has to not import sympy so that it can set some environment variables first (like for the cache or the ground types flags). I don't know if this is possible with `__main__.py`. So we should either figure out a way to do that, or else make it so those options can be changed after sympy has been imported. 
