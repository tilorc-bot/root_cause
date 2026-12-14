# 20062: Add a helper for per-object printing customization?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20062](https://github.com/sympy/sympy/issues/20062) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2020-09-09 |
| **Updated** | 2020-09-09 |

## Body

Would something like this make sense somewhere in the `sympy.printing` module?
```python
from sympy.printing.defaults import Printable
import copy

class WithSettings(Printable):
    """ Helper class to attach print settings to an object """
    def __init__(self, obj, **settings):
        self._obj = obj
        self._settings = settings

    def __do_print(self, printer):
        # make a copy of the printer with the specified setting applied
        new_printer = copy.copy(printer)
        new_printer._settings = copy.copy(new_printer._settings)
        new_printer._settings.update(self._settings)
        return new_printer._print(self._obj)

    _latex = _pretty = _sympystr = __do_print
```
This allows multiple printing mode to be used within a single (non-basic) object:
```python
>>> from sympy import latex, asin; from sympy.abc import x
>>> latex((asin(x), WithSettings(asin(x), inv_trig_style='power')))
#                                                     V--------V trig style only changed here
'\\left( \\operatorname{asin}{\\left(x \\right)}, \\  \\sin^{-1}{\\left(x \\right)}\\right)'
```
It also means that print settings can be customized per-cell in a jupyter notebook, by using `WithSettings(x, ...)` instead of `x`.
