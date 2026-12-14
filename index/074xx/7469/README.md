# 7469: automate checking of rst whitespace issues

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7469](https://github.com/sympy/sympy/issues/7469) |
| **State** | open |
| **Labels** | `Code quality`, `Documentation`, `Dropping Python 2`, `Testing` |
| **Opened** | 2014-05-05 |
| **Updated** | 2019-06-22 |

## Body

The code checker is not a good place for this (as it is set up to run all tests on only *py files). Somehow we should be cleaning the rst files. One option is to run `bin/strip_whitespace --recursive doc` at new release time. Another option is to make this part of the regular code/doc quality testing.

