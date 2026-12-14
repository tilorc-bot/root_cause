# 28989: Tuple of physics dyadics fails to pretty print

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28989](https://github.com/sympy/sympy/issues/28989) |
| **State** | open |
| **Labels** | `physics.vector`, `printing.pretty` |
| **Opened** | 2026-01-22 |
| **Updated** | 2026-06-03 |

## Body

Reproducer:

```python
In [1]: import sympy as sm

In [2]: import sympy.physics.mechanics as me

In [3]: sm.init_printing()

In [4]: A = me.ReferenceFrame('A')

In [5]: I = sm.symbols('I')

In [6]: I_A_Ao = I*me.outer(A.y, A.y) + I*me.outer(A.z, A.z)

In [7]: I_A_Ao
Out[7]: I a_y⊗a_y + I a_z⊗a_z

In [8]: I_A_Ao, I_A_Ao
Out[8]: ---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
File ~/miniconda/lib/python3.11/site-packages/IPython/core/formatters.py:770, in PlainTextFormatter.__call__(self, obj)
    763 stream = StringIO()
    764 printer = pretty.RepresentationPrinter(stream, self.verbose,
    765     self.max_width, self.newline,
    766     max_seq_length=self.max_seq_length,
    767     singleton_pprinters=self.singleton_printers,
    768     type_pprinters=self.type_printers,
    769     deferred_pprinters=self.deferred_printers)
--> 770 printer.pretty(obj)
    771 printer.flush()
    772 return stream.getvalue()

File ~/miniconda/lib/python3.11/site-packages/IPython/lib/pretty.py:395, in RepresentationPrinter.pretty(self, obj)
    392 for cls in _get_mro(obj_class):
    393     if cls in self.type_pprinters:
    394         # printer registered in self.type_pprinters
--> 395         return self.type_pprinters[cls](obj, self, cycle)
    396     else:
    397         # deferred printer
    398         printer = self._in_deferred_types(cls)

File ~/src/sympy/sympy/interactive/printing.py:83, in _init_ipython_printing.<locals>._print_plain(arg, p, cycle)
     81 """caller for pretty, for use in IPython 0.11"""
     82 if _can_print(arg):
---> 83     p.text(stringify_func(arg))
     84 else:
     85     p.text(IPython.lib.pretty.pretty(arg))

File ~/src/sympy/sympy/printing/printer.py:408, in _PrintFunction.__call__(self, *args, **kwargs)
    407 def __call__(self, *args, **kwargs):
--> 408     return self.__wrapped__(*args, **kwargs)

File ~/src/sympy/sympy/printing/pretty/pretty.py:2912, in pretty(expr, **settings)
   2909 uflag = pretty_use_unicode(use_unicode)
   2911 try:
-> 2912     return pp.doprint(expr)
   2913 finally:
   2914     pretty_use_unicode(uflag)

File ~/src/sympy/sympy/printing/pretty/pretty.py:66, in PrettyPrinter.doprint(self, expr)
     65 def doprint(self, expr):
---> 66     return self._print(expr).render(**self._settings)

File ~/src/sympy/sympy/printing/printer.py:332, in Printer._print(self, expr, **kwargs)
    330     printmethod = getattr(self, printmethodname, None)
    331     if printmethod is not None:
--> 332         return printmethod(expr, **kwargs)
    333 # Unknown object, fall back to the emptyPrinter.
    334 return self.emptyPrinter(expr)

File ~/src/sympy/sympy/printing/pretty/pretty.py:2434, in PrettyPrinter._print_tuple(self, t)
   2432     return prettyForm(*ptuple.parens('(', ')', ifascii_nougly=True))
   2433 else:
-> 2434     return self._print_seq(t, '(', ')')

File ~/src/sympy/sympy/printing/pretty/pretty.py:2406, in PrettyPrinter._print_seq(self, seq, left, right, delimiter, parenthesize, ifascii_nougly)
   2404     s = stringPict('')
   2405 else:
-> 2406     s = prettyForm(*stringPict.next(*pforms))
   2408 s = prettyForm(*s.parens(left, right, ifascii_nougly=ifascii_nougly))
   2409 return s

File ~/src/sympy/sympy/printing/pretty/stringpict.py:71, in stringPict.next(*args)
     69 #make a list of pictures, with equal height and baseline
     70 newBaseline = max(obj.baseline for obj in objects)
---> 71 newHeightBelowBaseline = max(
     72     obj.height() - obj.baseline
     73     for obj in objects)
     74 newHeight = newBaseline + newHeightBelowBaseline
     76 pictures = []

File ~/src/sympy/sympy/printing/pretty/stringpict.py:72, in <genexpr>(.0)
     69 #make a list of pictures, with equal height and baseline
     70 newBaseline = max(obj.baseline for obj in objects)
     71 newHeightBelowBaseline = max(
---> 72     obj.height() - obj.baseline
     73     for obj in objects)
     74 newHeight = newBaseline + newHeightBelowBaseline
     76 pictures = []

AttributeError: 'Fake' object has no attribute 'height'
```

This is a regression, as it works in SymPy 1.12.1:

```
((sympy-1.12.1))$ ipython
Python 3.11.14 | packaged by conda-forge | (main, Oct 22 2025, 22:46:25) [GCC 14.3.0]
Type 'copyright', 'credits' or 'license' for more information
IPython 9.9.0 -- An enhanced Interactive Python. Type '?' for help.
Tip: Run your doctests from within IPython for development and debugging. The special %doctest_mode command toggles a mode where the prompt, output and exceptions display matches as closely as possible that of the default Python interpreter.

In [1]: import sympy as sm

In [2]: import sympy.physics.mechanics as me

In [3]: sm.init_printing()

In [4]: I = sm.symbols('I')

In [5]: A = me.ReferenceFrame('A')

In [6]: I_A_Ao = I*me.outer(A.y, A.y) + I*me.outer(A.z, A.z)

In [7]: I_A_Ao
Out[7]: I a_y⊗a_y + I a_z⊗a_z

In [8]: I_A_Ao, I_A_Ao
Out[8]: (I a_y⊗a_y + I a_z⊗a_z, I a_y⊗a_y + I a_z⊗a_z)
```

Also fails in SymPy 1.13.2:

```
((sympy-1.13.2))$ ipython
Python 3.11.14 | packaged by conda-forge | (main, Oct 22 2025, 22:46:25) [GCC 14.3.0]
Type 'copyright', 'credits' or 'license' for more information
IPython 9.9.0 -- An enhanced Interactive Python. Type '?' for help.
Tip: You can change the editing mode of IPython to behave more like vi, or emacs.

In [1]: import sympy as sm

In [2]: import sympy.physics.mechanics as me

In [3]: I = sm.symbols('I')

In [4]: A = me.ReferenceFrame('A')

In [5]: I_A_Ao = I*me.outer(A.y, A.y) + I*me.outer(A.z, A.z)

In [6]: I_A_Ao
Out[6]: I*(A.y|A.y) + I*(A.z|A.z)

In [7]: sm.init_printing()

In [8]: I_A_Ao
Out[8]: I a_y⊗a_y + I a_z⊗a_z

In [9]: I_A_Ao, I_A_Ao
Out[9]: ---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
File ~/miniconda/lib/python3.11/site-packages/IPython/core/formatters.py:770, in PlainTextFormatter.__call__(self, obj)
    763 stream = StringIO()
    764 printer = pretty.RepresentationPrinter(stream, self.verbose,
    765     self.max_width, self.newline,
    766     max_seq_length=self.max_seq_length,
    767     singleton_pprinters=self.singleton_printers,
    768     type_pprinters=self.type_printers,
    769     deferred_pprinters=self.deferred_printers)
--> 770 printer.pretty(obj)
    771 printer.flush()
    772 return stream.getvalue()

File ~/miniconda/lib/python3.11/site-packages/IPython/lib/pretty.py:395, in RepresentationPrinter.pretty(self, obj)
    392 for cls in _get_mro(obj_class):
    393     if cls in self.type_pprinters:
    394         # printer registered in self.type_pprinters
--> 395         return self.type_pprinters[cls](obj, self, cycle)
    396     else:
    397         # deferred printer
    398         printer = self._in_deferred_types(cls)

File ~/src/sympy/sympy/interactive/printing.py:82, in _init_ipython_printing.<locals>._print_plain(arg, p, cycle)
     80 """caller for pretty, for use in IPython 0.11"""
     81 if _can_print(arg):
---> 82     p.text(stringify_func(arg))
     83 else:
     84     p.text(IPython.lib.pretty.pretty(arg))

File ~/src/sympy/sympy/printing/printer.py:372, in _PrintFunction.__call__(self, *args, **kwargs)
    371 def __call__(self, *args, **kwargs):
--> 372     return self.__wrapped__(*args, **kwargs)

File ~/src/sympy/sympy/printing/pretty/pretty.py:2869, in pretty(expr, **settings)
   2866 uflag = pretty_use_unicode(use_unicode)
   2868 try:
-> 2869     return pp.doprint(expr)
   2870 finally:
   2871     pretty_use_unicode(uflag)

File ~/src/sympy/sympy/printing/pretty/pretty.py:66, in PrettyPrinter.doprint(self, expr)
     65 def doprint(self, expr):
---> 66     return self._print(expr).render(**self._settings)

File ~/src/sympy/sympy/printing/printer.py:331, in Printer._print(self, expr, **kwargs)
    329     printmethod = getattr(self, printmethodname, None)
    330     if printmethod is not None:
--> 331         return printmethod(expr, **kwargs)
    332 # Unknown object, fall back to the emptyPrinter.
    333 return self.emptyPrinter(expr)

File ~/src/sympy/sympy/printing/pretty/pretty.py:2397, in PrettyPrinter._print_tuple(self, t)
   2395     return prettyForm(*ptuple.parens('(', ')', ifascii_nougly=True))
   2396 else:
-> 2397     return self._print_seq(t, '(', ')')

File ~/src/sympy/sympy/printing/pretty/pretty.py:2369, in PrettyPrinter._print_seq(self, seq, left, right, delimiter, parenthesize, ifascii_nougly)
   2367     s = stringPict('')
   2368 else:
-> 2369     s = prettyForm(*stringPict.next(*pforms))
   2371 s = prettyForm(*s.parens(left, right, ifascii_nougly=ifascii_nougly))
   2372 return s

File ~/src/sympy/sympy/printing/pretty/stringpict.py:71, in stringPict.next(*args)
     69 #make a list of pictures, with equal height and baseline
     70 newBaseline = max(obj.baseline for obj in objects)
---> 71 newHeightBelowBaseline = max(
     72     obj.height() - obj.baseline
     73     for obj in objects)
     74 newHeight = newBaseline + newHeightBelowBaseline
     76 pictures = []

File ~/src/sympy/sympy/printing/pretty/stringpict.py:72, in <genexpr>(.0)
     69 #make a list of pictures, with equal height and baseline
     70 newBaseline = max(obj.baseline for obj in objects)
     71 newHeightBelowBaseline = max(
---> 72     obj.height() - obj.baseline
     73     for obj in objects)
     74 newHeight = newBaseline + newHeightBelowBaseline
     76 pictures = []

AttributeError: 'Fake' object has no attribute 'height'
```

Needs bisecting betwen 1.12.1 and 1.13.2.
