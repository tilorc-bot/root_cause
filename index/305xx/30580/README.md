# 30580: limit((1/(x*log(log(x))))**(log(log(x))/log(x)), x, oo) gives "RecursionError: maximum recursion depth exceeded", should give zero

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30580](https://github.com/sympy/sympy/issues/30580) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-09-24 |
| **Updated** | 2026-09-28 |

## Body

This goes into recursion in SymPy 1.14.0, should give zero:
```
Python 3.11.15 (main, Mar  3 2026, 00:52:57) [Clang 21.0.0 (clang-2100.0.123.102)] on darwin
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import symbols, limit, log, oo
>>> x = symbols('x')
>>> limit((1/(x*log(log(x))))**(log(log(x))/log(x)), x, oo)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/series/limits.py", line 66, in limit
    return Limit(e, z, z0, dir).doit(deep=False)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/series/limits.py", line 384, in doit
    r = gruntz(e, z, z0, dir)
        ^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/series/gruntz.py", line 695, in gruntz
    r = limitinf(e0, z)
        ^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/series/gruntz.py", line 467, in limitinf
    return limitinf(c0, x)  # e0=0: lim f = lim c0
           ^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/series/gruntz.py", line 467, in limitinf
    return limitinf(c0, x)  # e0=0: lim f = lim c0
           ^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/series/gruntz.py", line 467, in limitinf
    return limitinf(c0, x)  # e0=0: lim f = lim c0
           ^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
             ^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/series/gruntz.py", line 467, in limitinf
    return limitinf(c0, x)  # e0=0: lim f = lim c0
           ^^^^^^^^^^^^^^^
.....
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/series/gruntz.py", line 466, in limitinf
    c0 = c0.cancel()
         ^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/core/expr.py", line 3813, in cancel
    return cancel(self, *gens, **args)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/polys/polytools.py", line 7380, in cancel
    R, (F, G) = sring((p, q), *gens, **args)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/polys/rings.py", line 164, in sring
    reps, opt = _parallel_dict_from_expr(exprs, opt)
                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/polys/polyutils.py", line 354, in _parallel_dict_from_expr
    reps, gens = _parallel_dict_from_expr_no_gens(exprs, opt)
                 ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/polys/polyutils.py", line 296, in _parallel_dict_from_expr_no_gens
    gens = _sort_gens(gens, opt=opt)
           ^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/polys/polyutils.py", line 108, in _sort_gens
    gens = sorted(gens, key=order_key)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/polys/polyutils.py", line 80, in order_key
    gen = str(gen)
          ^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/core/_print_helpers.py", line 29, in __str__
    return sstr(self, order=None)
           ^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/printer.py", line 408, in __call__
    return self.__wrapped__(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 993, in sstr
    s = p.doprint(expr)
        ^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/printer.py", line 293, in doprint
    return self._str(self._print(expr))
                     ^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/printer.py", line 332, in _print
    return printmethod(expr, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 162, in _print_Function
    return expr.func.__name__ + "(%s)" % self.stringify(expr.args, ", ")
                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 42, in stringify
    return sep.join([self.parenthesize(item, level) for item in args])
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 42, in <listcomp>
    return sep.join([self.parenthesize(item, level) for item in args])
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 39, in parenthesize
    return self._print(item)
           ^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/printer.py", line 332, in _print
    return printmethod(expr, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 365, in _print_Mul
    a_str = [self.parenthesize(x, prec, strict=False) for x in a]
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 365, in <listcomp>
    a_str = [self.parenthesize(x, prec, strict=False) for x in a]
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 39, in parenthesize
    return self._print(item)
           ^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/printer.py", line 332, in _print
    return printmethod(expr, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 162, in _print_Function
    return expr.func.__name__ + "(%s)" % self.stringify(expr.args, ", ")
                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 42, in stringify
    return sep.join([self.parenthesize(item, level) for item in args])
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 42, in <listcomp>
    return sep.join([self.parenthesize(item, level) for item in args])
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 39, in parenthesize
    return self._print(item)
           ^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/printer.py", line 332, in _print
    return printmethod(expr, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 659, in _print_Pow
    self.parenthesize(expr.base, PREC, strict=False))
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 39, in parenthesize
    return self._print(item)
           ^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/printer.py", line 332, in _print
    return printmethod(expr, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 162, in _print_Function
    return expr.func.__name__ + "(%s)" % self.stringify(expr.args, ", ")
                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 42, in stringify
    return sep.join([self.parenthesize(item, level) for item in args])
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 42, in <listcomp>
    return sep.join([self.parenthesize(item, level) for item in args])
                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/opt/homebrew/lib/python3.11/site-packages/sympy/printing/str.py", line 36, in parenthesize
    if (precedence(item) < level) or ((not strict) and precedence(item) <= level):
        ^^^^^^^^^^^^^^^^
RecursionError: maximum recursion depth exceeded
>>>
```
