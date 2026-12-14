# 17795: Using flake8 with multiple dispatch

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17795](https://github.com/sympy/sympy/issues/17795) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2019-10-24 |
| **Updated** | 2020-06-13 |

## Body

There are many flake8 errors in sets like:
```
sympy/sets/handlers/intersection.py:14:1: F811 redefinition of unused 'intersection_sets' from line 10
sympy/sets/handlers/intersection.py:18:1: F811 redefinition of unused 'intersection_sets' from line 14
sympy/sets/handlers/intersection.py:22:1: F811 redefinition of unused 'intersection_sets' from line 18
...
```
These are because the same function name is used repeatedly in multiple dispatch:
https://github.com/sympy/sympy/blob/be9bba32042e0d24fc4a7474842a95fb281b794d/sympy/sets/handlers/intersection.py#L10-L20
Is there a good way to tell flake8 that these are fine?
