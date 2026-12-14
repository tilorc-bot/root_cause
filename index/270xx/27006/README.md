# 27006: lambdify fails when `cse=True` and derivative are used as arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27006](https://github.com/sympy/sympy/issues/27006) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2024-08-27 |
| **Updated** | 2024-08-27 |

## Body

sympy 1.13.2.

 I'm currently dealing with a dynamical system and I need to extract some numerical information. I usually use `cse=True` with `lambdify`, but this time it fails:


```py
from sympy import *

L = Symbol('L')
rho = Symbol('rho')
t = Symbol('t')
m = Symbol('m')
g = Symbol('g')
omega = Function('omega')
theta = Function('theta')
expr = MutableDenseMatrix([[L**2*rho*omega(t)**2*sin(theta(t))/2 - L**2*rho*cos(theta(t))*Derivative(omega(t), t)/2 + L*m*omega(t)**2*sin(theta(t)) - L*m*cos(theta(t))*Derivative(omega(t), t), -L**2*rho*omega(t)**2*cos(theta(t))/2 - L**2*rho*sin(theta(t))*Derivative(omega(t), t)/2 - L*g*rho - L*m*omega(t)**2*cos(theta(t)) - L*m*sin(theta(t))*Derivative(omega(t), t) - g*m, 0]])

arguments = (
    [theta(t), omega(t)] +
    [theta(t).diff(t), omega(t).diff(t)] +
    [L, g, m, rho]
)

# this works fine
f1 = lambdify(arguments, expr, cse=False)

# this raises error:
f2 = lambdify(arguments, expr, cse=True)
```
```text
---------------------------------------------------------------------------
PrintMethodNotImplementedError            Traceback (most recent call last)
Cell In[19], line 6
      1 arguments = (
      2     [theta(t), omega(t)] +
      3     [theta(t).diff(t), omega(t).diff(t)] +
      4     [L, g, m, rho]
      5 )
----> 6 f = lambdify(arguments, expr, cse=True)

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/utilities/lambdify.py:880](http://localhost:8888/lab/tree/Sympy%20Book/sympy-book/envs/plot/lib/python3.12/site-packages/sympy/utilities/lambdify.py#line=879), in lambdify(args, expr, modules, printer, use_imps, dummify, cse, docstring_limit)
    878 else:
    879     cses, _expr = (), expr
--> 880 funcstr = funcprinter.doprint(funcname, iterable_args, _expr, cses=cses)
    882 # Collect the module imports from the code printers.
    883 imp_mod_lines = []

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/utilities/lambdify.py:1169](http://localhost:8888/lab/tree/Sympy%20Book/sympy-book/envs/plot/lib/python3.12/site-packages/sympy/utilities/lambdify.py#line=1168), in _EvaluatorPrinter.doprint(self, funcname, args, expr, cses)
   1167         funcbody.append('del {}'.format(self._exprrepr(s)))
   1168     else:
-> 1169         funcbody.append('{} = {}'.format(self._exprrepr(s), self._exprrepr(e)))
   1171 str_expr = _recursive_to_string(self._exprrepr, expr)
   1173 if '\n' in str_expr:

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/printing/codeprinter.py:172](http://localhost:8888/lab/tree/Sympy%20Book/sympy-book/envs/plot/lib/python3.12/site-packages/sympy/printing/codeprinter.py#line=171), in CodePrinter.doprint(self, expr, assign_to)
    169 self._not_supported = set()
    170 self._number_symbols = set()
--> 172 lines = self._print(expr).splitlines()
    174 # format the output
    175 if self._settings["human"]:

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/printing/printer.py:331](http://localhost:8888/lab/tree/Sympy%20Book/sympy-book/envs/plot/lib/python3.12/site-packages/sympy/printing/printer.py#line=330), in Printer._print(self, expr, **kwargs)
    329     printmethod = getattr(self, printmethodname, None)
    330     if printmethod is not None:
--> 331         return printmethod(expr, **kwargs)
    332 # Unknown object, fall back to the emptyPrinter.
    333 return self.emptyPrinter(expr)

File [~/Documents/Development/envs/plot/lib/python3.12/site-packages/sympy/printing/codeprinter.py:582](http://localhost:8888/lab/tree/Sympy%20Book/sympy-book/envs/plot/lib/python3.12/site-packages/sympy/printing/codeprinter.py#line=581), in CodePrinter._print_not_supported(self, expr)
    580 def _print_not_supported(self, expr):
    581     if self._settings.get('strict', False):
--> 582         raise PrintMethodNotImplementedError("Unsupported by %s: %s" % (str(type(self)), str(type(expr))) + \
    583                          "\nSet the printer option 'strict' to False in order to generate partially printed code.")
    584     try:
    585         self._not_supported.add(expr)

PrintMethodNotImplementedError: Unsupported by <class 'sympy.printing.numpy.SciPyPrinter'>: <class 'sympy.core.function.Derivative'>
Set the printer option 'strict' to False in order to generate partially printed code.
```
