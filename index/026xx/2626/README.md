# 2626: IndexedBase objects ignore constraints

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2626](https://github.com/sympy/sympy/issues/2626) |
| **State** | open |
| **Labels** | `assumptions`, `tensor` |
| **Opened** | 2013-11-24 |
| **Updated** | 2021-11-19 |

## Body

Tested on: sympy 0.7.3

Consider the following code:

```
from sympy import *
from sympy.tensor import IndexedBase

init_printing()

Psi = Symbol('Psi', complex=True, real=False)
print(Psi.is_real)
print(Psi.is_complex)

print

Psi = IndexedBase(Symbol('Psi', complex=True, real=False))
print(Psi.is_real)
print(Psi.is_complex)
print(Psi[0].is_real)
print(Psi[0].is_complex)
```

Its output is

```
False
True

False
False
False
False
```

In other words, `IndexedBase` objects silently ignore constraints passed to them.

