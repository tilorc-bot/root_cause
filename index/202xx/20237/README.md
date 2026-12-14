# 20237: Replacement with a tuple causes a printing error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20237](https://github.com/sympy/sympy/issues/20237) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2020-10-10 |
| **Updated** | 2020-10-10 |

## Body

I recently hit this error that took me a bit to debug. In my code, I eventually found a line like:

```
d[k] = v,
```

which had an accidental trailing comma, making a dictionary value a tuple. I used this dictionary for `xreplace()` and `subs()` but I came across a bug many hundreds of lines later when I tried to print and expression that had this replacement tuple in it.

I guess replacing something in an expression tree with a tuple gives a valid expression. I'm not sure if it should or not. If it is valid, I think it should likely print. If it isn't valid, make the replacement should be rejected.

Here is a simple example:

```
In [1]: import sympy as sm

In [2]: t = sm.symbols('t')

In [3]: F = sm.Function('F')(t)

In [4]: a, b, c = sm.symbols('a, b, c')

In [5]: expr = sm.Matrix([a + b + c])

In [6]: repl = {b: (F,)}

In [7]: expr2 = expr.xreplace(repl)

In [8]: expr2
Out[8]: ---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
~/miniconda/lib/python3.7/site-packages/IPython/core/formatters.py in __call__(self, obj)
    700                 type_pprinters=self.type_printers,
    701                 deferred_pprinters=self.deferred_printers)
--> 702             printer.pretty(obj)
    703             printer.flush()
    704             return stream.getvalue()

~/miniconda/lib/python3.7/site-packages/IPython/lib/pretty.py in pretty(self, obj)
    392                         if cls is not object \
    393                                 and callable(cls.__dict__.get('__repr__')):
--> 394                             return _repr_pprint(obj, self, cycle)
    395 
    396             return _default_pprint(obj, self, cycle)

~/miniconda/lib/python3.7/site-packages/IPython/lib/pretty.py in _repr_pprint(obj, p, cycle)
    698     """A pprint that just redirects to the normal repr function."""
    699     # Find newlines and replace them with p.break_()
--> 700     output = repr(obj)
    701     lines = output.splitlines()
    702     with p.group():

~/miniconda/lib/python3.7/site-packages/sympy/matrices/matrices.py in __repr__(self)
    840 
    841     def __repr__(self):
--> 842         return sstr(self)
    843 
    844     def __str__(self):

~/miniconda/lib/python3.7/site-packages/sympy/printing/str.py in sstr(expr, **settings)
    899 
    900     p = StrPrinter(settings)
--> 901     s = p.doprint(expr)
    902 
    903     return s

~/miniconda/lib/python3.7/site-packages/sympy/printing/printer.py in doprint(self, expr)
    249     def doprint(self, expr):
    250         """Returns printer's representation for expr (as a string)"""
--> 251         return self._str(self._print(expr))
    252 
    253     def _print(self, expr, **kwargs):

~/miniconda/lib/python3.7/site-packages/sympy/printing/printer.py in _print(self, expr, **kwargs)
    287                 printmethod = '_print_' + cls.__name__
    288                 if hasattr(self, printmethod):
--> 289                     return getattr(self, printmethod)(expr, **kwargs)
    290             # Unknown object, fall back to the emptyPrinter. Checks what type of
    291             # decimal separator to print.

~/miniconda/lib/python3.7/site-packages/sympy/printing/str.py in _print_MutableDenseMatrix(self, expr)
    243 
    244     def _print_MutableDenseMatrix(self, expr):
--> 245         return self._print_MatrixBase(expr)
    246 
    247     def _print_ImmutableMatrix(self, expr):

~/miniconda/lib/python3.7/site-packages/sympy/printing/str.py in _print_MatrixBase(self, expr)
    224 
    225     def _print_MatrixBase(self, expr):
--> 226         return expr._format_str(self)
    227 
    228     def _print_MutableSparseMatrix(self, expr):

~/miniconda/lib/python3.7/site-packages/sympy/matrices/matrices.py in _format_str(self, printer)
    855             return 'Matrix(%s, %s, [])' % (self.rows, self.cols)
    856         if self.rows == 1:
--> 857             return "Matrix([%s])" % self.table(printer, rowsep=',\n')
    858         return "Matrix([\n%s])" % self.table(printer, rowsep=',\n')
    859 

~/miniconda/lib/python3.7/site-packages/sympy/matrices/matrices.py in table(self, printer, rowstart, rowend, rowsep, colsep, align)
   2089             res.append([])
   2090             for j in range(self.cols):
-> 2091                 s = printer._print(self[i, j])
   2092                 res[-1].append(s)
   2093                 maxlen[j] = max(len(s), maxlen[j])

~/miniconda/lib/python3.7/site-packages/sympy/printing/printer.py in _print(self, expr, **kwargs)
    287                 printmethod = '_print_' + cls.__name__
    288                 if hasattr(self, printmethod):
--> 289                     return getattr(self, printmethod)(expr, **kwargs)
    290             # Unknown object, fall back to the emptyPrinter. Checks what type of
    291             # decimal separator to print.

~/miniconda/lib/python3.7/site-packages/sympy/printing/str.py in _print_Add(self, expr, order)
     49 
     50     def _print_Add(self, expr, order=None):
---> 51         terms = self._as_ordered_terms(expr, order=order)
     52 
     53         PREC = precedence(expr)

~/miniconda/lib/python3.7/site-packages/sympy/printing/printer.py in _as_ordered_terms(self, expr, order)
    306             return list(expr.args)
    307         else:
--> 308             return expr.as_ordered_terms(order=order)

~/miniconda/lib/python3.7/site-packages/sympy/core/expr.py in as_ordered_terms(self, order, data)
   1145 
   1146         key, reverse = self._parse_order(order)
-> 1147         terms, gens = self.as_terms()
   1148 
   1149         if not any(term.is_Order for term, _ in terms):

~/miniconda/lib/python3.7/site-packages/sympy/core/expr.py in as_terms(self)
   1175 
   1176         for term in Add.make_args(self):
-> 1177             coeff, _term = term.as_coeff_Mul()
   1178 
   1179             coeff = complex(coeff)

AttributeError: 'Tuple' object has no attribute 'as_coeff_Mul'
```
