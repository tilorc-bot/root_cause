# 6870: NameError soon after using last result (_)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6870](https://github.com/sympy/sympy/issues/6870) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Live`, `imported` |
| **Opened** | 2013-04-22 |
| **Updated** | 2021-11-19 |

## Body

```
Python console for SymPy 0.7.2 (Python 2.5.2)

These commands were executed:
>>> from __future__ import division
>>> from sympy import *
>>> x, y, z, t = symbols('x y z t')
>>> k, m, n = symbols('k m n', integer=True)
>>> f, g, h = symbols('f g h', cls=Function)

Documentation can be found at http://docs.sympy.org/ .

>>> d = Symbol("d")
>>> d
d

>>> d-_
0

>>> type(_)
<class′sympy.core.numbers.Zero′>

>>> d
d

>>> d+2
Exception in SymPy Live of type 
<type 'exceptions.NameError'>
for reference the last 5 stack trace entries are
Traceback (most recent call last):
  File "/base/data/home/apps/s~sympy-live-hrd/34.366402816395225014/shell.py", line 760, in post
    live.evaluate(statement, session, printer, stream)
  File "/base/data/home/apps/s~sympy-live-hrd/34.366402816395225014/shell.py", line 364, in evaluate
    exec code in statement_module.__dict__
  File "<string>", line 1, in <module>
NameError: name 'd' is not defined
>>> d = Symbol("s")
Exception in SymPy Live of type 
<type 'exceptions.NameError'>
for reference the last 5 stack trace entries are
Traceback (most recent call last):
  File "/base/data/home/apps/s~sympy-live-hrd/34.366402816395225014/shell.py", line 760, in post
    live.evaluate(statement, session, printer, stream)
  File "/base/data/home/apps/s~sympy-live-hrd/34.366402816395225014/shell.py", line 364, in evaluate
    exec code in statement_module.__dict__
  File "<string>", line 1, in <module>
NameError: name 'd' is not defined
```

Original issue for #6870: http://code.google.com/p/sympy/issues/detail?id=3771
Original author: https://code.google.com/u/114192710964070619463/

