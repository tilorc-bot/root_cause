# 7392: ReferenceFrame doesn't follow arg conventions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7392](https://github.com/sympy/sympy/issues/7392) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2014-04-09 |
| **Updated** | 2017-03-25 |

## Body

See http://stackoverflow.com/a/22942206/161801. The args of a reference frame should all be Basic subclasses, and the args should be a tuple. Furthermore, `expr.func(*expr.args) == expr` should hold. 

@sympy/mechanics 

