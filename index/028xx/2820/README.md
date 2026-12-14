# 2820: sympy.init_printing() ignores ipython's precision settings

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2820](https://github.com/sympy/sympy/issues/2820) |
| **State** | open |
| **Labels** | `Enhancement`, `IPython`, `printing` |
| **Opened** | 2014-01-23 |
| **Updated** | 2020-04-01 |

## Body

The precision setting of ipython seems to be ignored. I'm not aware if there is a _symponic_ way to set the output precision manually. This is quite necessary when using the latex printer, otherwise I often have to scroll to see the entire line.

``` python
$ ipython2 
Python 2.7.6 (default, Nov 26 2013, 12:52:49) 
Type "copyright", "credits" or "license" for more information.

IPython 1.1.0 -- An enhanced Interactive Python.
?         -> Introduction and overview of IPython's features.
%quickref -> Quick reference.
help      -> Python's own help system.
object?   -> Details about 'object', use 'object??' for extra details.


In [1]: 23.4/1.54
Out[1]: 15.194805194805193

In [2]: %precision 4
Out[2]: u'%.4f'

In [3]: 23.4/1.54
Out[3]: 15.1948

In [4]: from sympy import *

In [5]: 23.4/1.54
Out[5]: 15.1948

In [6]: init_printing()

In [7]: 23.4/1.54
Out[7]: 15.1948051948
```

Thanks for your great work.

