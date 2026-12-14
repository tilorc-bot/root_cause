# 14032: Typos in codebase for using built-in function names as variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14032](https://github.com/sympy/sympy/issues/14032) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2018-01-29 |
| **Updated** | 2019-02-27 |

## Body

In the codebase, there are some variables which are named as built-in function of the python core modules, like this [one](https://github.com/sympy/sympy/blob/master/sympy/solvers/deutils.py#L182)
`type = kwargs.get('type', None)`
where type is a built in function for identifying the class of a object or a variable. This kind of typos will look very strange to the newcomers like me. So these typos should be changed to a suitable names.

Also, for testing, some testing files should be there for checking general typos, is it already?
