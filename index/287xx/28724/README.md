# 28724: Fourier series of simple trig formulas

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28724](https://github.com/sympy/sympy/issues/28724) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2025-12-09 |
| **Updated** | 2026-01-13 |

## Body

I am working on sympy version 1.13.1 in jupyter version 4.4.0

There is a previous closed issue on a similar but not identical problem:

https://github.com/sympy/sympy/issues/15701

```
import sympy as sp
x=sp.Symbol('x',real=True)
sp.fourier_series(sp.sin(x),(x,-sp.pi,sp.pi))
```

This results in:
```
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/IPython/core/formatters.py:406](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/IPython/core/formatters.py#line=405), in BaseFormatter.__call__(self, obj)
    404     method = get_real_method(obj, self.print_method)
    405     if method is not None:
--> 406         return method()
    407     return None
    408 else:

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/core/_print_helpers.py:64](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/core/_print_helpers.py#line=63), in Printable._repr_latex_(self)
     55 """
     56 IPython[/Jupyter](http://localhost:8888/Jupyter) LaTeX printing
     57 
   (...)     61 SymPy objects, like lists and dictionaries of expressions.
     62 """
     63 from sympy.printing.latex import latex
---> 64 s = latex(self, mode='plain')
     65 return "$\\displaystyle %s$" % s

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/printer.py:372](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/printer.py#line=371), in _PrintFunction.__call__(self, *args, **kwargs)
    371 def __call__(self, *args, **kwargs):
--> 372     return self.__wrapped__(*args, **kwargs)

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/latex.py:3179](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/latex.py#line=3178), in latex(expr, **settings)
   2964 @print_function(LatexPrinter)
   2965 def latex(expr, **settings):
   2966     r"""Convert the given expression to LaTeX string representation.
   2967 
   2968     Parameters
   (...)   3177 
   3178     """
-> 3179     return LatexPrinter(settings).doprint(expr)

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/latex.py:266](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/latex.py#line=265), in LatexPrinter.doprint(self, expr)
    265 def doprint(self, expr) -> str:
--> 266     tex = Printer.doprint(self, expr)
    268     if self._settings['mode'] == 'plain':
    269         return tex

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/printer.py:292](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/printer.py#line=291), in Printer.doprint(self, expr)
    290 def doprint(self, expr):
    291     """Returns printer's representation for expr (as a string)"""
--> 292     return self._str(self._print(expr))

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/printer.py:331](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/printer.py#line=330), in Printer._print(self, expr, **kwargs)
    329     printmethod = getattr(self, printmethodname, None)
    330     if printmethod is not None:
--> 331         return printmethod(expr, **kwargs)
    332 # Unknown object, fall back to the emptyPrinter.
    333 return self.emptyPrinter(expr)

File [~/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/latex.py:2370](http://localhost:8888/home/mike/.local/pipx/venvs/jupyterlab/lib/python3.11/site-packages/sympy/printing/latex.py#line=2369), in LatexPrinter._print_FourierSeries(self, s)
   2369 def _print_FourierSeries(self, s):
-> 2370     if s.an.formula is S.Zero and s.bn.formula is S.Zero:
   2371         return self._print(s.a0)
   2372     return self._print_Add(s.truncate()) + r' + \ldots'

AttributeError: 'Dict' object has no attribute 'formula'
```
If I add x:

```
sp.fourier_series(sp.sin(x)+x,(x,-sp.pi,sp.pi))
```

we get:

$\displaystyle 3 \sin{\left(x \right)} - \sin{\left(2 x \right)} + \frac{2 \sin{\left(3 x \right)}}{3} + \ldots$

Ideally I would like to define simple fourier series and then do some algebra such as multiplying (I want to apply to a non-linear problem) where the result would convolute the coefficients and so on.
