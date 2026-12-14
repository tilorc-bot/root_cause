# 17279: aborted test(slow=True) keeps running

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17279](https://github.com/sympy/sympy/issues/17279) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2019-07-27 |
| **Updated** | 2019-07-27 |

## Body

It seems impossible to stop the slow tests (at least when called from within isympy):

```
Python 3.7.3 (default, Apr  3 2019, 05:39:12)
[GCC 8.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
(SymPyConsole)
>>> test(slow=True)
=========================================================== test process starts ===========================================================executable:         /usr/bin/python3  (3.7.3-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       gmpy 2.1.0a4
numpy:              None
random seed:        52644119
hash randomization: on (PYTHONHASHSEED=2226275025)

sympy/assumptions/tests/test_query.py[13] ..^CK^CKTrue
>>>
>>> .
KeyboardInterrupt
>>> K
>>> ..
```
This is 100% reproducible:
- start the tests
- abort with Ctrl-C
- the isympy input prompt is shown, everything seems normal at first
- but the tests keep running and printing to the terminal.
