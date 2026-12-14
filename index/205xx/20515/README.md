# 20515: Using pint with sympy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20515](https://github.com/sympy/sympy/issues/20515) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2020-11-30 |
| **Updated** | 2020-12-12 |

## Body

I was trying to solve some differential equations where I have inconsistent units with a mix of **mks** and **US**. But here I 'm getting some error when I 'm using the sympy.Function. 
I want to solve   $ \frac{dP}{dZ}=  exp $

```
from pint import UnitRegistry
import sympy as sm
import numpy as np

ureg = UnitRegistry()

m = 104.4 *ureg.lb/ureg.hr
A = 0.01414 * ureg.ft**2
G = m/A
Z = sm.Symbol("Z") * ureg.ft
P = sm.Function("P")(Z)
rho = (P*ureg.atm/(10*ureg.atm))*(0.413 * ureg.lb/ureg.ft**3)
viscocity = 0.0673*ureg.lb/(ureg.ft* ureg.hr)
fi = 0.45
Dp = (1/4)*ureg.inch
gc = 1 *(ureg.kg *ureg.m)/(ureg.N*ureg.s**2)


exp = (-G/(rho*gc*Dp))*((1-fi)/fi**3)*(150*(1-fi)*viscocity/Dp + 1.75 * G)
exp.to_base_units()
```
```

---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
c:\python38\lib\site-packages\sympy\printing\pretty\pretty.py in _print_seq(self, seq, left, right, delimiter, parenthesize)
   2138             for item in seq:
-> 2139                 pform = self._print(item)
   2140 

c:\python38\lib\site-packages\sympy\printing\printer.py in _print(self, expr, **kwargs)
    288                 if hasattr(self, printmethod):
--> 289                     return getattr(self, printmethod)(expr, **kwargs)
    290             # Unknown object, fall back to the emptyPrinter. Checks what type of

c:\python38\lib\site-packages\sympy\printing\pretty\pretty.py in _print_Quantity(self, e)
   2620     def _print_Quantity(self, e):
-> 2621         if e.name.name == 'degree':
   2622             pform = self._print(u"\N{DEGREE SIGN}")

AttributeError: 'str' object has no attribute 'name'

During handling of the above exception, another exception occurred:

AttributeError                            Traceback (most recent call last)
c:\python38\lib\site-packages\IPython\core\formatters.py in __call__(self, obj)
    700                 type_pprinters=self.type_printers,
    701                 deferred_pprinters=self.deferred_printers)
--> 702             printer.pretty(obj)
    703             printer.flush()
    704             return stream.getvalue()

c:\python38\lib\site-packages\IPython\lib\pretty.py in pretty(self, obj)
    389                             meth = cls._repr_pretty_
    390                             if callable(meth):
--> 391                                 return meth(obj, self, cycle)
    392                         if cls is not object \
    393                                 and callable(cls.__dict__.get('__repr__')):

c:\python38\lib\site-packages\pint\quantity.py in _repr_pretty_(self, p, cycle)
    404             super()._repr_pretty_(p, cycle)
    405         else:
--> 406             p.pretty(self.magnitude)
    407             p.text(" ")
    408             p.pretty(self.units)

c:\python38\lib\site-packages\IPython\lib\pretty.py in pretty(self, obj)
    375                 if cls in self.type_pprinters:
    376                     # printer registered in self.type_pprinters
--> 377                     return self.type_pprinters[cls](obj, self, cycle)
    378                 else:
    379                     # deferred printer

c:\python38\lib\site-packages\sympy\interactive\printing.py in _print_plain(arg, p, cycle)
     87         """caller for pretty, for use in IPython 0.11"""
     88         if _can_print_latex(arg):
---> 89             p.text(stringify_func(arg))
     90         else:
     91             p.text(IPython.lib.pretty.pretty(arg))

c:\python38\lib\site-packages\sympy\printing\pretty\pretty.py in pretty(expr, **settings)
   2648 
   2649     try:
-> 2650         return pp.doprint(expr)
   2651     finally:
   2652         pretty_use_unicode(uflag)

c:\python38\lib\site-packages\sympy\printing\pretty\pretty.py in doprint(self, expr)
     63 
     64     def doprint(self, expr):
---> 65         return self._print(expr).render(**self._settings)
     66 
     67     # empty op so _print(stringPict) returns the same

c:\python38\lib\site-packages\sympy\printing\printer.py in _print(self, expr, **kwargs)
    287                 printmethod = '_print_' + cls.__name__
    288                 if hasattr(self, printmethod):
--> 289                     return getattr(self, printmethod)(expr, **kwargs)
    290             # Unknown object, fall back to the emptyPrinter. Checks what type of
    291             # decimal separator to print.

c:\python38\lib\site-packages\sympy\printing\pretty\pretty.py in _print_Mul(self, product)
   1822                 b[i] = prettyForm(*self._print(b[i]).parens())
   1823             else:
-> 1824                 b[i] = self._print(b[i])
   1825 
   1826         # Construct a pretty form

c:\python38\lib\site-packages\sympy\printing\printer.py in _print(self, expr, **kwargs)
    287                 printmethod = '_print_' + cls.__name__
    288                 if hasattr(self, printmethod):
--> 289                     return getattr(self, printmethod)(expr, **kwargs)
    290             # Unknown object, fall back to the emptyPrinter. Checks what type of
    291             # decimal separator to print.

c:\python38\lib\site-packages\sympy\printing\pretty\pretty.py in _print_Function(self, e, sort, func_name)
   1426         # optional argument func_name for supplying custom names
   1427         # XXX works only for applied functions
-> 1428         return self._helper_print_function(e.func, e.args, sort=sort, func_name=func_name)
   1429 
   1430     def _print_mathieuc(self, e):

c:\python38\lib\site-packages\sympy\printing\pretty\pretty.py in _helper_print_function(self, func, args, sort, func_name, delimiter, elementwise)
   1463             )
   1464 
-> 1465         prettyArgs = prettyForm(*self._print_seq(args, delimiter=delimiter).parens())
   1466 
   1467         pform = prettyForm(

c:\python38\lib\site-packages\sympy\printing\pretty\pretty.py in _print_seq(self, seq, left, right, delimiter, parenthesize)
   2158             s = None
   2159             for item in seq:
-> 2160                 pform = self.doprint(item)
   2161                 if parenthesize(item):
   2162                     pform = prettyForm(*pform.parens())

c:\python38\lib\site-packages\sympy\printing\pretty\pretty.py in doprint(self, expr)
     63 
     64     def doprint(self, expr):
---> 65         return self._print(expr).render(**self._settings)
     66 
     67     # empty op so _print(stringPict) returns the same

c:\python38\lib\site-packages\sympy\printing\printer.py in _print(self, expr, **kwargs)
    287                 printmethod = '_print_' + cls.__name__
    288                 if hasattr(self, printmethod):
--> 289                     return getattr(self, printmethod)(expr, **kwargs)
    290             # Unknown object, fall back to the emptyPrinter. Checks what type of
    291             # decimal separator to print.

c:\python38\lib\site-packages\sympy\printing\pretty\pretty.py in _print_Quantity(self, e)
   2619 
   2620     def _print_Quantity(self, e):
-> 2621         if e.name.name == 'degree':
   2622             pform = self._print(u"\N{DEGREE SIGN}")
   2623             return pform

AttributeError: 'str' object has no attribute 'name'

-257308.495542829/P(Z) kilogram/(meter2 second2)

​


```
