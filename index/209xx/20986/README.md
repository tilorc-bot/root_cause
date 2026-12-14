# 20986: The hep module does not contain the fifth gamma matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20986](https://github.com/sympy/sympy/issues/20986) |
| **State** | open |
| **Labels** | `physics`, `physics.quantum` |
| **Opened** | 2021-02-20 |
| **Updated** | 2024-03-03 |

## Body

The [High energy physics](https://docs.sympy.org/latest/modules/physics/hep/index.html) module makes it possible to work with [gamma matrices](https://en.wikipedia.org/wiki/Gamma_matrices), which are common in particle physics. However, it does not contain an implementation for the fifth gamma matrix, which severely limits the usefulness of the module.

The fifth gamma matrix can be defined using the levi-civita tensor and the other gamma matrices. However, this does not work in the hep module. If i try to implement it as described in the wikipedia article linked above:


```python
import sympy as sp
from sympy import I
from sympy.tensor.tensor import tensor_indices
from sympy.physics.hep.gamma_matrices import GammaMatrix as G, LorentzIndex, gamma_trace

eps = LorentzIndex.epsilon
i0,i1,i2,i3,i4,i5 = tensor_indices('i_0:6', LorentzIndex)
G5 = I / sp.factorial(4) * eps(-i0, -i1, -i2, -i3) * G(i0) * G(i1) * G(i2) * G(i3)
G5
```
This gives the following error:
```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
~/.local/lib/python3.8/site-packages/IPython/core/formatters.py in __call__(self, obj)
    700                 type_pprinters=self.type_printers,
    701                 deferred_pprinters=self.deferred_printers)
--> 702             printer.pretty(obj)
    703             printer.flush()
    704             return stream.getvalue()

~/.local/lib/python3.8/site-packages/IPython/lib/pretty.py in pretty(self, obj)
    392                         if cls is not object \
    393                                 and callable(cls.__dict__.get('__repr__')):
--> 394                             return _repr_pprint(obj, self, cycle)
    395 
    396             return _default_pprint(obj, self, cycle)

~/.local/lib/python3.8/site-packages/IPython/lib/pretty.py in _repr_pprint(obj, p, cycle)
    698     """A pprint that just redirects to the normal repr function."""
    699     # Find newlines and replace them with p.break_()
--> 700     output = repr(obj)
    701     lines = output.splitlines()
    702     with p.group():

~/.local/lib/python3.8/site-packages/sympy/core/_print_helpers.py in __str__(self)
     27     def __str__(self):
     28         from sympy.printing.str import sstr
---> 29         return sstr(self, order=None)
     30 
     31     __repr__ = __str__

~/.local/lib/python3.8/site-packages/sympy/printing/printer.py in __call__(self, *args, **kwargs)
    371 
    372     def __call__(self, *args, **kwargs):
--> 373         return self.__wrapped__(*args, **kwargs)
    374 
    375     @property

~/.local/lib/python3.8/site-packages/sympy/printing/str.py in sstr(expr, **settings)
    890 
    891     p = StrPrinter(settings)
--> 892     s = p.doprint(expr)
    893 
    894     return s

~/.local/lib/python3.8/site-packages/sympy/printing/printer.py in doprint(self, expr)
    289     def doprint(self, expr):
    290         """Returns printer's representation for expr (as a string)"""
--> 291         return self._str(self._print(expr))
    292 
    293     def _print(self, expr, **kwargs):

~/.local/lib/python3.8/site-packages/sympy/printing/printer.py in _print(self, expr, **kwargs)
    327                 printmethod = '_print_' + cls.__name__
    328                 if hasattr(self, printmethod):
--> 329                     return getattr(self, printmethod)(expr, **kwargs)
    330             # Unknown object, fall back to the emptyPrinter.
    331             return self.emptyPrinter(expr)

~/.local/lib/python3.8/site-packages/sympy/printing/str.py in _print_TensMul(self, expr)
    411     def _print_TensMul(self, expr):
    412         # prints expressions like "A(a)", "3*A(a)", "(1+x)*A(a)"
--> 413         sign, args = expr._get_args_for_traditional_printer()
    414         return sign + "*".join(
    415             [self.parenthesize(arg, precedence(expr)) for arg in args]

~/.local/lib/python3.8/site-packages/sympy/tensor/tensor.py in _get_args_for_traditional_printer(self)
   3483     def _get_args_for_traditional_printer(self):
   3484         args = list(self.args)
-> 3485         if (self.coeff < 0) == True:
   3486             # expressions like "-A(a)"
   3487             sign = "-"

~/.local/lib/python3.8/site-packages/sympy/core/decorators.py in _func(self, other)
    265             if not isinstance(other, expectedcls):
    266                 return retval
--> 267             return func(self, other)
    268 
    269         return _func

~/.local/lib/python3.8/site-packages/sympy/core/expr.py in __lt__(self, other)
    373     def __lt__(self, other):
    374         from .relational import StrictLessThan
--> 375         return StrictLessThan(self, other)
    376 
    377     def __trunc__(self):

~/.local/lib/python3.8/site-packages/sympy/core/relational.py in __new__(cls, lhs, rhs, **options)
    698             for me in (lhs, rhs):
    699                 if me.is_extended_real is False:
--> 700                     raise TypeError("Invalid comparison of non-real %s" % me)
    701                 if me is S.NaN:
    702                     raise TypeError("Invalid NaN comparison")

TypeError: Invalid comparison of non-real I/24
```

Trying to omit the imaginary number, i get this error when trying to use the trace funciton

```python
import sympy as sp
from sympy import I
from sympy.tensor.tensor import tensor_indices
from sympy.physics.hep.gamma_matrices import GammaMatrix as G, LorentzIndex, gamma_trace

eps = LorentzIndex.epsilon
i0,i1,i2,i3,i4,i5 = tensor_indices('i_0:6', LorentzIndex)
G5 = 1 / sp.factorial(4) * eps(-i0, -i1, -i2, -i3) * G(i0) * G(i1) * G(i2) * G(i3)
gamma_trace(G(i0) * G(i1) * G(i2) * G(i3) * G5)
```
```
--------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-6-eac103a99dc7> in <module>
      7 i0,i1,i2,i3,i4,i5 = tensor_indices('i_0:6', LorentzIndex)
      8 G5 = 1 / sp.factorial(4) * eps(-i0, -i1, -i2, -i3) * G(i0) * G(i1) * G(i2) * G(i3)
----> 9 gamma_trace(G(i0) * G(i1) * G(i2) * G(i3) * G5)

~/.local/lib/python3.8/site-packages/sympy/physics/hep/gamma_matrices.py in gamma_trace(t)
    191         return res
    192     t = _simplify_single_line(t)
--> 193     res = _trace_single_line(t)
    194     return res
    195 

~/.local/lib/python3.8/site-packages/sympy/physics/hep/gamma_matrices.py in _trace_single_line(t)
    303         return TensAdd(*a)
    304     elif isinstance(t, (Tensor, TensMul)):
--> 305         r = t.coeff*_trace_single_line1(t)
    306         return r
    307     else:

~/.local/lib/python3.8/site-packages/sympy/physics/hep/gamma_matrices.py in _trace_single_line1(t)
    285                 args.append(t2)
    286             t3 = TensAdd(*args)
--> 287             t3 = _trace_single_line(t3)
    288             return t3
    289         else:

~/.local/lib/python3.8/site-packages/sympy/physics/hep/gamma_matrices.py in _trace_single_line(t)
    300     t = t.expand()
    301     if isinstance(t, TensAdd):
--> 302         a = [_trace_single_line1(x)*x.coeff for x in t.args]
    303         return TensAdd(*a)
    304     elif isinstance(t, (Tensor, TensMul)):

~/.local/lib/python3.8/site-packages/sympy/physics/hep/gamma_matrices.py in <listcomp>(.0)
    300     t = t.expand()
    301     if isinstance(t, TensAdd):
--> 302         a = [_trace_single_line1(x)*x.coeff for x in t.args]
    303         return TensAdd(*a)
    304     elif isinstance(t, (Tensor, TensMul)):

~/.local/lib/python3.8/site-packages/sympy/physics/hep/gamma_matrices.py in _trace_single_line1(t)
    285                 args.append(t2)
    286             t3 = TensAdd(*args)
--> 287             t3 = _trace_single_line(t3)
    288             return t3
    289         else:

~/.local/lib/python3.8/site-packages/sympy/physics/hep/gamma_matrices.py in _trace_single_line(t)
    300     t = t.expand()
    301     if isinstance(t, TensAdd):
--> 302         a = [_trace_single_line1(x)*x.coeff for x in t.args]
    303         return TensAdd(*a)
    304     elif isinstance(t, (Tensor, TensMul)):

~/.local/lib/python3.8/site-packages/sympy/physics/hep/gamma_matrices.py in <listcomp>(.0)
    300     t = t.expand()
    301     if isinstance(t, TensAdd):
--> 302         a = [_trace_single_line1(x)*x.coeff for x in t.args]
    303         return TensAdd(*a)
    304     elif isinstance(t, (Tensor, TensMul)):

~/.local/lib/python3.8/site-packages/sympy/physics/hep/gamma_matrices.py in _trace_single_line1(t)
    295             if not t3:
    296                 return t3
--> 297             t3 = t3.contract_metric(g)
    298             return t3
    299 

~/.local/lib/python3.8/site-packages/sympy/tensor/tensor.py in contract_metric(self, g)
   3623         if self != expr:
   3624             expr = expr.canon_bp()
-> 3625             return expr.contract_metric(g)
   3626         pos_map = self._get_indices_to_args_pos()
   3627         args = list(self.args)

AttributeError: 'Zero' object has no attribute 'contract_metric'
```
