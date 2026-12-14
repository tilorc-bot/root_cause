# 31777: TransferFunction accepts a non-polynomial numerator despite its documented TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31777](https://github.com/sympy/sympy/issues/31777) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-14 |
| **Updated** | 2026-12-14 |

## Body

### Description

The [`TransferFunction` documentation](https://docs.sympy.org/latest/modules/physics/control/lti.html#sympy.physics.control.lti.TransferFunction) says the constructor raises `TypeError` when the numerator or denominator is neither a number nor a polynomial. A numerator of `sin(s)` is accepted even though it is not a polynomial in the transfer variable `s`.

### Minimal reproducer

```python
from sympy import Symbol, sin
from sympy.physics.control import TransferFunction

s = Symbol("s")
print(TransferFunction(sin(s), s**2, s))
```

### Actual behavior

The constructor returns `TransferFunction(sin(s), s**2, s)` without raising an exception.

### Expected behavior

The documented behavior is to raise `TypeError`. If accepting non-polynomial expressions is intentional, could the documentation clarify which expressions the constructor accepts?

### Environment

SymPy 1.14.0, Python 3.12
