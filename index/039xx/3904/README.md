# 3904: missing docstrings in core

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#3904](https://github.com/sympy/sympy/issues/3904) |
| **State** | open |
| **Labels** | `Bug`, `Documentation`, `assumptions`, `core`, `imported` |
| **Opened** | 2008-04-24 |
| **Updated** | 2024-01-27 |

## Body

bc.. In [5]: x.evalf?
Type:       instancemethod
Base Class: <type 'instancemethod'>
String Form:    <bound method Symbol.evalf of x>
Namespace:  Interactive
File:       /home/ondra/sympy/sympy/core/basic.py
Definition: x.evalf(self, precision=None)
Docstring:
    <no docstring>

In [1]: x.leadterm?
Type:       instancemethod
Base Class: <type 'instancemethod'>
String Form:    <bound method Symbol.leadterm of x>
Namespace:  Interactive
File:       /home/ondra/sympy/sympy/core/basic.py
Definition: x.leadterm(self, x)
Docstring:
    <no docstring>

In [4]: x.nseries?
Type:       instancemethod
Base Class: <type 'instancemethod'>
String Form:    <bound method Symbol.nseries of x>
Namespace:  Interactive
File:       /home/ondra/sympy/sympy/core/basic.py
Definition: x.nseries(self, x, x0, n)
Docstring:
    <no docstring>

In [6]: x.doit?
Type:       instancemethod
Base Class: <type 'instancemethod'>
String Form:    <bound method Symbol.doit of x>
Namespace:  Interactive
File:       /home/ondra/sympy/sympy/core/basic.py
Definition: x.doit(self, **hints)
Docstring:
    <no docstring>

p. Original issue for "#3904":https://github.com/sympy/sympy/issues/3904: "http://code.google.com/p/sympy/issues/detail?id=805":http://code.google.com/p/sympy/issues/detail?id=805

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

