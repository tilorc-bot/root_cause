# 12060: ``_clash`` influance ``1j`` in ``sympy.sympify`` input

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12060](https://github.com/sympy/sympy/issues/12060) |
| **State** | open |
| **Labels** | `core.sympify` |
| **Opened** | 2017-01-19 |
| **Updated** | 2017-01-23 |

## Body

In following code:
```
>>> import sympy
>> from sympy.abc import _clash

>> s = sympy.sympify('1j')
>> s, type(s)

>>> s = sympy.sympify('1j', locals=_clash)
>>> s, type(s)

I <class 'sympy.core.numbers.ImaginaryUnit'>
I <class 'sympy.core.symbol.Symbol'>
```

I believe that in second case a result should still be equivalent to ``sympy.I``.
``1j`` is not defined in ``_clash``.
