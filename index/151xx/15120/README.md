# 15120: simplification of matrix expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15120](https://github.com/sympy/sympy/issues/15120) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2018-08-21 |
| **Updated** | 2019-01-31 |

## Body

From https://stackoverflow.com/questions/51943198/how-to-simplify-matrix-expressions-in-sympy

```py
import sympy as sy
n = sy.symbols('n')
A = sy.MatrixSymbol("A",n,n)
B = sy.MatrixSymbol("B",n,n)
C = sy.MatrixSymbol("C",n,n)
M = A.inverse()*B.inverse() - A.inverse()*C*B.inverse()
a = B.inverse()*M.inverse()*A.inverse()
```

The question is how to simplify the expression, which is `B^-1*(A^-1*B^-1 - A^-1*C*B^-1)^-1*A^-1`. The expression can be simplified by factoring out the A^-1 from the inner term on the left and B^-1 on the right, which cancels the whole thing to `(I - C)**-1`. 

I expected nc_simplify to do this, but it didn't change the expression. `factor` did something, but it fails when you try to print it

```pytb
>>> b = factor(a)
>>> b
Traceback (most recent call last):
  File "./sympy/core/basic.py", line 408, in __repr__
    return sstr(self, order=None)
  File "./sympy/printing/str.py", line 847, in sstr
    s = p.doprint(expr)
  File "./sympy/printing/printer.py", line 249, in doprint
    return self._str(self._print(expr))
  File "./sympy/printing/printer.py", line 287, in _print
    return getattr(self, printmethod)(expr, **kwargs)
  File "./sympy/printing/str.py", line 335, in _print_MatMul
    [self.parenthesize(arg, precedence(expr)) for arg in expr.args]
  File "./sympy/printing/str.py", line 335, in <listcomp>
    [self.parenthesize(arg, precedence(expr)) for arg in expr.args]
  File "./sympy/printing/str.py", line 33, in parenthesize
    return self._print(item)
  File "./sympy/printing/printer.py", line 287, in _print
    return getattr(self, printmethod)(expr, **kwargs)
  File "./sympy/printing/str.py", line 212, in _print_Inverse
    return "%s^-1" % self.parenthesize(I.arg, PRECEDENCE["Pow"])
  File "./sympy/printing/str.py", line 31, in parenthesize
    return "(%s)" % self._print(item)
  File "./sympy/printing/printer.py", line 287, in _print
    return getattr(self, printmethod)(expr, **kwargs)
  File "./sympy/printing/str.py", line 344, in _print_MatAdd
    for arg in expr.args]
  File "./sympy/printing/str.py", line 344, in <listcomp>
    for arg in expr.args]
  File "./sympy/printing/str.py", line 33, in parenthesize
    return self._print(item)
  File "./sympy/printing/printer.py", line 287, in _print
    return getattr(self, printmethod)(expr, **kwargs)
  File "./sympy/printing/str.py", line 335, in _print_MatMul
    [self.parenthesize(arg, precedence(expr)) for arg in expr.args]
TypeError: sequence item 1: expected str instance, Symbol found
>>> pprint(b)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "./sympy/printing/pretty/pretty.py", line 2381, in pretty_print
    use_unicode_sqrt_char=use_unicode_sqrt_char))
  File "./sympy/printing/pretty/pretty.py", line 2341, in pretty
    return pp.doprint(expr)
  File "./sympy/printing/pretty/pretty.py", line 62, in doprint
    return self._print(expr).render(**self._settings)
  File "./sympy/printing/printer.py", line 287, in _print
    return getattr(self, printmethod)(expr, **kwargs)
  File "./sympy/printing/pretty/pretty.py", line 846, in _print_MatMul
    args[i] = self._print(a)
  File "./sympy/printing/printer.py", line 287, in _print
    return getattr(self, printmethod)(expr, **kwargs)
  File "./sympy/printing/pretty/pretty.py", line 858, in _print_MatPow
    pform = self._print(expr.base)
  File "./sympy/printing/printer.py", line 287, in _print
    return getattr(self, printmethod)(expr, **kwargs)
  File "./sympy/printing/pretty/pretty.py", line 77, in _print_Symbol
    symb = pretty_symbol(e.name)
  File "./sympy/printing/pretty/pretty_symbology.py", line 510, in pretty_symbol
    name, sups, subs = split_super_sub(symb_name)
  File "./sympy/printing/conventions.py", line 30, in split_super_sub
    if len(text) == 0:
TypeError: object of type 'Symbol' has no len()
```
