# 14390: suppress warning from dispatch in tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14390](https://github.com/sympy/sympy/issues/14390) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2018-03-05 |
| **Updated** | 2019-02-26 |

## Body

```
sympy/multipledispatch/tests/test_core.py[10] ..../home/travis/virtualenv/python2.7.14/lib/python2.7/site-packages/sympy-1.1.2.dev0-py2.7.egg/sympy/multipledispatch/dispatcher.py:26: AmbiguityWarning: 
Ambiguities exist in dispatched function f
The following signatures may result in ambiguous behavior:
	[A, C], [C, A]
Consider making the following additions:
@dispatch(C, C)
def f(...)
  warn(warning_text(dispatcher.name, ambiguities), AmbiguityWarning)
......                    [OK]

```
