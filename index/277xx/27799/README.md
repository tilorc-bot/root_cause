# 27799: PrintMethodNotImplementedError when trying to use nsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27799](https://github.com/sympy/sympy/issues/27799) |
| **State** | open |
| **Labels** | `solvers.nsolve` |
| **Opened** | 2025-03-20 |
| **Updated** | 2025-03-30 |

## Body

```python
from sympy import *
K=Symbol("K")
z=Symbol("z")
G=K*(z+1)*(z+1/3)/z/(z+1/2)/(z-1)
nsolve((1+G,abs(z)-1),(K,z),(1,1j))
```

produces:
```python
Traceback (most recent call last):
  File "/home/paul/Documents/paul/personal/waiting for name/controls/go.py", line 6, in <module>
    nsolve((1+G,abs(z)-1),(K,z),(1,1j))
    ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/utilities/decorator.py", line 87, in func_wrapper
    return func(*args, **kwargs)
  File "/usr/lib/python3.13/site-packages/sympy/solvers/solvers.py", line 3102, in nsolve
    J = lambdify(fargs, J, modules)
  File "/usr/lib/python3.13/site-packages/sympy/utilities/lambdify.py", line 880, in lambdify
    funcstr = funcprinter.doprint(funcname, iterable_args, _expr, cses=cses)
  File "/usr/lib/python3.13/site-packages/sympy/utilities/lambdify.py", line 1171, in doprint
    str_expr = _recursive_to_string(self._exprrepr, expr)
  File "/usr/lib/python3.13/site-packages/sympy/utilities/lambdify.py", line 966, in _recursive_to_string
    return doprint(arg)
  File "/usr/lib/python3.13/site-packages/sympy/printing/codeprinter.py", line 172, in doprint
    lines = self._print(expr).splitlines()
            ~~~~~~~~~~~^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/printer.py", line 331, in _print
    return printmethod(expr, **kwargs)
  File "/usr/lib/python3.13/site-packages/sympy/printing/pycode.py", line 284, in <lambda>
    lambda self, expr: self._print_MatrixBase(expr)
                       ~~~~~~~~~~~~~~~~~~~~~~^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/pycode.py", line 274, in _print_MatrixBase
    return "%s(%s)" % (func, self._print(expr.tolist()))
                             ~~~~~~~~~~~^^^^^^^^^^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/printer.py", line 331, in _print
    return printmethod(expr, **kwargs)
  File "/usr/lib/python3.13/site-packages/sympy/printing/str.py", line 232, in _print_list
    return "[%s]" % self.stringify(expr, ", ")
                    ~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/str.py", line 41, in stringify
    return sep.join([self.parenthesize(item, level) for item in args])
                     ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/str.py", line 38, in parenthesize
    return self._print(item)
           ~~~~~~~~~~~^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/printer.py", line 331, in _print
    return printmethod(expr, **kwargs)
  File "/usr/lib/python3.13/site-packages/sympy/printing/str.py", line 232, in _print_list
    return "[%s]" % self.stringify(expr, ", ")
                    ~~~~~~~~~~~~~~^^^^^^^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/str.py", line 41, in stringify
    return sep.join([self.parenthesize(item, level) for item in args])
                     ~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/str.py", line 38, in parenthesize
    return self._print(item)
           ~~~~~~~~~~~^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/printer.py", line 331, in _print
    return printmethod(expr, **kwargs)
  File "/usr/lib/python3.13/site-packages/sympy/printing/codeprinter.py", line 565, in _print_Mul
    a_str = [self.parenthesize(x, prec) for x in a]
             ~~~~~~~~~~~~~~~~~^^^^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/str.py", line 36, in parenthesize
    return "(%s)" % self._print(item)
                    ~~~~~~~~~~~^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/printer.py", line 331, in _print
    return printmethod(expr, **kwargs)
  File "/usr/lib/python3.13/site-packages/sympy/printing/str.py", line 57, in _print_Add
    t = self._print(term)
  File "/usr/lib/python3.13/site-packages/sympy/printing/printer.py", line 331, in _print
    return printmethod(expr, **kwargs)
  File "/usr/lib/python3.13/site-packages/sympy/printing/codeprinter.py", line 565, in _print_Mul
    a_str = [self.parenthesize(x, prec) for x in a]
             ~~~~~~~~~~~~~~~~~^^^^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/str.py", line 38, in parenthesize
    return self._print(item)
           ~~~~~~~~~~~^^^^^^
  File "/usr/lib/python3.13/site-packages/sympy/printing/printer.py", line 331, in _print
    return printmethod(expr, **kwargs)
  File "/usr/lib/python3.13/site-packages/sympy/printing/codeprinter.py", line 582, in _print_not_supported
    raise PrintMethodNotImplementedError("Unsupported by %s: %s" % (str(type(self)), str(type(expr))) + \
                     "\nSet the printer option 'strict' to False in order to generate partially printed code.")
sympy.printing.codeprinter.PrintMethodNotImplementedError: Unsupported by <class 'sympy.printing.pycode.MpmathPrinter'>: <class 'sympy.core.function.Derivative'>
Set the printer option 'strict' to False in order to generate partially printed code.
```

