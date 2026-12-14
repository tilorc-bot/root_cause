# 29080: is_polynomial can be incorrect for dependent terms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29080](https://github.com/sympy/sympy/issues/29080) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2026-02-02 |
| **Updated** | 2026-02-02 |

## Body

```python
>>> from sympy import *
>>> from sympy.abc import x
>>> eq = x + 1/x
>>> eq.is_polynomial(x)
False
>>> eq.is_polynomial(1/x)  # <-- should be False because replacing of the 1/x leaves the free symbol x as next line shows
True
>>> eq.xreplace({1/x:y}).has_free(*(1/x).free_symbols)
True
```

Trying to create a Poly from eq with either x or 1/x as the generator fails (as it should).
