# 19372: don't use mutable defaults for functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19372](https://github.com/sympy/sympy/issues/19372) |
| **State** | open |
| **Labels** | `Code quality` |
| **Opened** | 2020-05-19 |
| **Updated** | 2020-05-19 |

## Body

A vexing problem was encountered while working on #19261 which was the result of using a mutable default for `repl_dict` in the `matches` routines. Such mutable defaults are used when setting arguments to `=[]` and `={}` -- there are about 70 cases of each of these.

These can be fixed by using tuple or None (and then internally providing [] or {} if the value is None).

Perhaps a code-quality test should added that checks for the use of such mutable objects?
