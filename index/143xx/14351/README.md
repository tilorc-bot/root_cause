# 14351: Should indexing a Symbol produce Indexed?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14351](https://github.com/sympy/sympy/issues/14351) |
| **State** | open |
| **Labels** | `Needs Decision`, `core` |
| **Opened** | 2018-02-28 |
| **Updated** | 2018-02-28 |

## Body

This seems to come up on StackOverflow a lot ([example](https://stackoverflow.com/questions/49016294/get-gradient-and-hessian-of-objective-in-pyomo/49023605#49023605)). Should Indexing a Symbol create an Indexed object automatically? The pro is that it would make Indexed a lot more visible to people who think that there is no way to use indexed variables. The con is that we are [already in a mess](https://github.com/sympy/sympy/issues/3539) because we make `Symbol.__call__` create a `Function`. So I'm not sure if we should do it. 

Note for new contributors: this issue is for discussion. It is **not** ready for a patch, until we agree it is a good idea. 


