# 7111: latex(globals()) gives TypeError: unbound method _latex() must be called with TableForm instance as first argument (got LatexPrinter instance instead)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7111](https://github.com/sympy/sympy/issues/7111) |
| **State** | open |
| **Labels** | `SymPy Live`, `printing` |
| **Opened** | 2013-09-10 |
| **Updated** | 2019-04-16 |

## Body

```
In SymPy Live, with the latex printer enabled

>>> globals()
Traceback (most recent call last):
  File "/base/data/home/apps/s~sympy-live-hrd/39.369438448182393855/shell.py", line 363, in displayhook
    print stringify_func(arg)
  File "/base/data/home/apps/s~sympy-live-hrd/39.369438448182393855/shell.py", line 81, in <lambda>
    'latex': lambda arg: latex(arg, mode="equation*"),
  File "/base/data/home/apps/s~sympy-live-hrd/39.369438448182393855/sympy/sympy/printing/latex.py", line 1789, in latex
    return LatexPrinter(settings).doprint(expr)
  File "/base/data/home/apps/s~sympy-live-hrd/39.369438448182393855/sympy/sympy/printing/latex.py", line 114, in doprint
    tex = Printer.doprint(self, expr)
  File "/base/data/home/apps/s~sympy-live-hrd/39.369438448182393855/sympy/sympy/printing/printer.py", line 231, in doprint
    return self._str(self._print(expr))
  File "/base/data/home/apps/s~sympy-live-hrd/39.369438448182393855/sympy/sympy/printing/printer.py", line 255, in _print
    return getattr(self, printmethod)(expr, *args, **kwargs)
  File "/base/data/home/apps/s~sympy-live-hrd/39.369438448182393855/sympy/sympy/printing/latex.py", line 1242, in _print_dict
    items.append("%s : %s" % (self._print(key), self._print(val)))
  File "/base/data/home/apps/s~sympy-live-hrd/39.369438448182393855/sympy/sympy/printing/printer.py", line 248, in _print
    return getattr(expr, self.printmethod)(self, *args, **kwargs)
TypeError: unbound method _latex() must be called with TableForm instance as first argument (got LatexPrinter instance instead)

This is clearly a bug in the printer.
```

Original issue for #7111: http://code.google.com/p/sympy/issues/detail?id=4012
Original author: https://code.google.com/u/asmeurer@gmail.com/

