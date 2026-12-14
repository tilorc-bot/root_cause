# 15182: LaTeX display on Jupyter noteboook fails if inside evaluate(False)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15182](https://github.com/sympy/sympy/issues/15182) |
| **State** | open |
| **Labels** | `IPython`, `printing` |
| **Opened** | 2018-09-02 |
| **Updated** | 2019-01-31 |

## Body

I have the following code on an IPython notebook:

```python
import sympy
from sympy.core.evaluate import evaluate
from sympy import latex
sympy.init_printing()
from IPython.display import display_latex, Math

X, mu, sigma, n = sympy.symbols(r"\bar{X} \mu \sigma n")
eq = (X-mu)/(sigma/sympy.sqrt(n))
display_latex(eq)
```

This works fine. However if I use the `display_latex()` function inside an `evaluate(False)` context, it fails with an infinite recursion error:

```python
with evaluate(False):
    display_latex(eq)
```
```.pytb
---------------------------------------------------------------------------
RecursionError                            Traceback (most recent call last)
C:\Anaconda\lib\site-packages\IPython\core\formatters.py in __call__(self, obj)
    339                 pass
    340             else:
--> 341                 return printer(obj)
    342             # Finally look for special method names
    343             method = get_real_method(obj, self.print_method)

C:\Anaconda\lib\site-packages\sympy\interactive\printing.py in _print_latex_text(o)
    160         """
    161         if _can_print_latex(o):
--> 162             s = latex(o, mode='plain', **settings)
    163             s = s.replace(r'\dag', r'\dagger')
    164             s = s.strip('$')

C:\Anaconda\lib\site-packages\sympy\printing\latex.py in latex(expr, **settings)
   2153     """
   2154 
-> 2155     return LatexPrinter(settings).doprint(expr)
   2156 
   2157 

C:\Anaconda\lib\site-packages\sympy\printing\latex.py in doprint(self, expr)
    173 
    174     def doprint(self, expr):
--> 175         tex = Printer.doprint(self, expr)
    176 
    177         if self._settings['mode'] == 'plain':

C:\Anaconda\lib\site-packages\sympy\printing\printer.py in doprint(self, expr)
    231     def doprint(self, expr):
    232         """Returns printer's representation for expr (as a string)"""
--> 233         return self._str(self._print(expr))
    234 
    235     def _print(self, expr, *args, **kwargs):

C:\Anaconda\lib\site-packages\sympy\printing\printer.py in _print(self, expr, *args, **kwargs)
    255                 printmethod = '_print_' + cls.__name__
    256                 if hasattr(self, printmethod):
--> 257                     return getattr(self, printmethod)(expr, *args, **kwargs)
    258             # Unknown object, fall back to the emptyPrinter.
    259             return self.emptyPrinter(expr)

C:\Anaconda\lib\site-packages\sympy\printing\latex.py in _print_Mul(self, expr)
    398             tex += convert(expr)
    399         else:
--> 400             snumer = convert(numer)
    401             sdenom = convert(denom)
    402             ldenom = len(sdenom.split())

C:\Anaconda\lib\site-packages\sympy\printing\latex.py in convert(expr)
    376 
    377                 for i, term in enumerate(args):
--> 378                     term_tex = self._print(term)
    379 
    380                     if self._needs_mul_brackets(term, first=(i == 0),

C:\Anaconda\lib\site-packages\sympy\printing\printer.py in _print(self, expr, *args, **kwargs)
    255                 printmethod = '_print_' + cls.__name__
    256                 if hasattr(self, printmethod):
--> 257                     return getattr(self, printmethod)(expr, *args, **kwargs)
    258             # Unknown object, fall back to the emptyPrinter.
    259             return self.emptyPrinter(expr)

C:\Anaconda\lib\site-packages\sympy\printing\latex.py in _print_Add(self, expr, order)
    300             else:
    301                 tex += " + "
--> 302             term_tex = self._print(term)
    303             if self._needs_add_brackets(term):
    304                 term_tex = r"\left(%s\right)" % term_tex

C:\Anaconda\lib\site-packages\sympy\printing\printer.py in _print(self, expr, *args, **kwargs)
    255                 printmethod = '_print_' + cls.__name__
    256                 if hasattr(self, printmethod):
--> 257                     return getattr(self, printmethod)(expr, *args, **kwargs)
    258             # Unknown object, fall back to the emptyPrinter.
    259             return self.emptyPrinter(expr)

C:\Anaconda\lib\site-packages\sympy\printing\latex.py in _print_Mul(self, expr)
    396             # use the original expression here, since fraction() may have
    397             # altered it when producing numer and denom
--> 398             tex += convert(expr)
    399         else:
    400             snumer = convert(numer)

C:\Anaconda\lib\site-packages\sympy\printing\latex.py in convert(expr)
    376 
    377                 for i, term in enumerate(args):
--> 378                     term_tex = self._print(term)
    379 
    380                     if self._needs_mul_brackets(term, first=(i == 0),

... last 3 frames repeated, from the frame below ...

C:\Anaconda\lib\site-packages\sympy\printing\printer.py in _print(self, expr, *args, **kwargs)
    255                 printmethod = '_print_' + cls.__name__
    256                 if hasattr(self, printmethod):
--> 257                     return getattr(self, printmethod)(expr, *args, **kwargs)
    258             # Unknown object, fall back to the emptyPrinter.
    259             return self.emptyPrinter(expr)

RecursionError: maximum recursion depth exceeded while calling a Python object
```

Some testing has revealed that `latex()` has the key to the problem, since a straight `print()` will not exhibit the error. However, it appears there's also some hidden state involved, since if I first use `latex()` and then change the line to `print()`, the error will still show up. For `print()` to work again I have to restart the kernel.

```python
import sys, jupyter_client, IPython
print("Versions:\nOS: Windows 10 64-bit\nSympy: " + sympy.__version__ +
      '\nPython: ' + sys.version +
      '\nIPython: ' + IPython.__version__ +
      '\nJupyter client: ' + jupyter_client.__version__)
```
```
Versions:
OS: Windows 10 64-bit
Sympy: 1.1.1
Python: 3.6.4 |Anaconda, Inc.| (default, Jan 16 2018, 10:21:59) [MSC v.1900 32 bit (Intel)]
IPython: 6.2.1
Jupyter client: 5.2.2
```

