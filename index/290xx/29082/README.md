# 29082: `ask` fails to deduce properties of `n` from assumptions on `-n`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29082](https://github.com/sympy/sympy/issues/29082) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2026-02-03 |
| **Updated** | 2026-02-26 |

## Body

`ask`  currently fails to handle some deductions from given assumptions on `-n`. For example

```python
from sympy import Q, Symbol, ask

n = Symbol('n')
print(ask(Q.odd(n), Q.odd(-n))) # prints None, expected True
print(ask(Q.odd(-n), Q.odd(n))) # prints True

print(ask(Q.even(n), Q.even(-n))) # prints None, expected True
print(ask(Q.even(-n), Q.even(n))) # prints True

print(ask(Q.integer(n), Q.integer(-n))) # prints None, expected True
print(ask(Q.integer(-n), Q.integer(n))) # prints True

print(ask(Q.real(n), Q.real(-n))) # prints None, expected True
print(ask(Q.real(-n), Q.real(n))) # prints True
```

An example where it correctly deduces this is:
```python
print(ask(Q.zero(n), Q.zero(-n))) # prints True
print(ask(Q.zero(-n), Q.zero(n))) # prints True
```


Code Tested on:
Py version: Python 3.13.5
OS: Ubuntu 24.04.3
Version of sympy: Master branch of sympy (1.15.0.dev0)
