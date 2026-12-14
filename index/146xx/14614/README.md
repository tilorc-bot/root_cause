# 14614: Determine closed form equations, and autogenerate code.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14614](https://github.com/sympy/sympy/issues/14614) |
| **State** | open |
| **Labels** | `codegen`, `parsing` |
| **Opened** | 2018-04-09 |
| **Updated** | 2019-02-26 |

## Body

The OP in [this stack overflow question](https://stackoverflow.com/questions/49708069/any-analytical-math-solver-as-preprocessor) is suggesting some sort of code preprocessing where equations provided in some raw form are analyzed and solved for closed form, if it exists; code, and maybe tests are then automatically generated.

This issue is to **draw attention** to, and **generate a discussion** for a possible **new feature** that might serve a need, and, doesn't seem very hard to implement (yet could be).

