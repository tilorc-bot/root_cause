# 17820: sstr() fails on custom objects

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17820](https://github.com/sympy/sympy/issues/17820) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2019-10-29 |
| **Updated** | 2020-06-23 |

## Body

I'm trying to make a custom symbol. `sstr()`  to guess that it's a `sympy.stats.Normal` based on the class name and tries to look up the attribute. Is this the intended  behavior?


```py

In [16]: class Normal(sympy.Symbol):pass                                                                                                                                                                                                                                                               

In [17]: sympy.printing.sstr(Normal('N'))                                                                                                                                                                                                                                                              
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-17-86c871c6a321> in <module>
----> 1 sympy.printing.sstr(Normal('N'))

~/.pyenv/versions/3.7.3/lib/python3.7/site-packages/sympy/printing/str.py in sstr(expr, **settings)
    838 
    839     p = StrPrinter(settings)
--> 840     s = p.doprint(expr)
    841 
    842     return s

~/.pyenv/versions/3.7.3/lib/python3.7/site-packages/sympy/printing/printer.py in doprint(self, expr)
    247     def doprint(self, expr):
    248         """Returns printer's representation for expr (as a string)"""
--> 249         return self._str(self._print(expr))
    250 
    251     def _print(self, expr, **kwargs):

~/.pyenv/versions/3.7.3/lib/python3.7/site-packages/sympy/printing/printer.py in _print(self, expr, **kwargs)
    285                 printmethod = '_print_' + cls.__name__
    286                 if hasattr(self, printmethod):
--> 287                     return getattr(self, printmethod)(expr, **kwargs)
    288             # Unknown object, fall back to the emptyPrinter.
    289             return self.emptyPrinter(expr)

~/.pyenv/versions/3.7.3/lib/python3.7/site-packages/sympy/printing/str.py in _print_Normal(self, expr)
    344 
    345     def _print_Normal(self, expr):
--> 346         return "Normal(%s, %s)" % (self._print(expr.mu), self._print(expr.sigma))
    347 
    348     def _print_Order(self, expr):

AttributeError: 'Normal' object has no attribute 'mu'

```
