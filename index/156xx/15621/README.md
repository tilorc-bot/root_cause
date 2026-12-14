# 15621: README should refer to docs/README.rst for Dependencies

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15621](https://github.com/sympy/sympy/issues/15621) |
| **State** | open |
| **Labels** | `Documentation` |
| **Opened** | 2018-12-13 |
| **Updated** | 2019-01-24 |

## Body

The [README](https://github.com/AnimeshSinha1309/SympyRepo/blob/master/README.rst) file in the repository suggests that we generate the docs using `make html` right away, but the docs do not compile. The file **docs/README.rst** includes what packages we need to install to compile the documentation.

This should be mentioned in the main _README_, that we go to _docs/README_ and check for the packages. Will make it easier to start off quick.
