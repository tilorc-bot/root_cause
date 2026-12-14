# 12158: Pretty printing doesn't print alphabetical subscripts properly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12158](https://github.com/sympy/sympy/issues/12158) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2017-02-11 |
| **Updated** | 2019-02-12 |

## Body

```
moorepants@garuda:src(master)$ ipython
Python 3.5.2 |Continuum Analytics, Inc.| (default, Jul  2 2016, 17:53:06) 
Type "copyright", "credits" or "license" for more information.

IPython 5.1.0 -- An enhanced Interactive Python.
?         -> Introduction and overview of IPython's features.
%quickref -> Quick reference.
help      -> Python's own help system.
object?   -> Details about 'object', use 'object??' for extra details.

In [1]: from sympy import symbols, init_printing

In [2]: init_printing()

In [3]: mW = symbols('m_W')

In [4]: mW
Out[4]: m_W
```
