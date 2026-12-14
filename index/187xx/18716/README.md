# 18716: Finding the nullspace of a MatrixSymbol yields strange error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18716](https://github.com/sympy/sympy/issues/18716) |
| **State** | open |
| **Labels** | `matrices`, `matrices.expressions` |
| **Opened** | 2020-02-24 |
| **Updated** | 2020-02-24 |

## Body

```python
MatrixSymbol('T',3,3).as_explicit().nullspace()
```
yields the following stack trace in ipython:
```
In [3]: MatrixSymbol('T', 3, 3).as_explicit().nullspace()                                                                             
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-3-b205883bf35c> in <module>
----> 1 MatrixSymbol('T', 3,3).as_explicit().nullspace()

~/.local/lib/python3.7/site-packages/sympy/matrices/matrices.py in nullspace(self, simplify, iszerofunc)
   1009         """
   1010 
-> 1011         reduced, pivots = self.rref(iszerofunc=iszerofunc, simplify=simplify)
   1012 
   1013         free_vars = [i for i in range(self.cols) if i not in pivots]

~/.local/lib/python3.7/site-packages/sympy/matrices/matrices.py in rref(self, iszerofunc, simplify, pivots, normalize_last)
    941         ret, pivot_cols = self._eval_rref(iszerofunc=iszerofunc,
    942                                           simpfunc=simpfunc,
--> 943                                           normalize_last=normalize_last)
    944         if pivots:
    945             ret = (ret, pivot_cols)

~/.local/lib/python3.7/site-packages/sympy/matrices/matrices.py in _eval_rref(self, iszerofunc, simpfunc, normalize_last)
    593         reduced, pivot_cols, swaps = self._row_reduce(iszerofunc, simpfunc,
    594                                                       normalize_last, normalize=True,
--> 595                                                       zero_above=True)
    596         return reduced, pivot_cols
    597 

~/.local/lib/python3.7/site-packages/sympy/matrices/matrices.py in _row_reduce(self, iszerofunc, simpfunc, normalize_last, normalize, zero_above)                                                                                                                         
    712             pivot_offset, pivot_val, \
    713             assumed_nonzero, newly_determined = _find_reasonable_pivot(
--> 714                 get_col(piv_col)[piv_row:], iszerofunc, simpfunc)
    715 
    716             # _find_reasonable_pivot may have simplified some things

~/.local/lib/python3.7/site-packages/sympy/matrices/matrices.py in _find_reasonable_pivot(col, iszerofunc, simpfunc)
   5325         if possible_zeros[i] is not None:
   5326             continue
-> 5327         if x.equals(S.Zero):
   5328             # ``.iszero`` may return False with
   5329             # an implicit assumption (e.g., ``x.equals(0)``

~/.local/lib/python3.7/site-packages/sympy/core/expr.py in equals(self, other, failing_expression)
    755             return False
    756 
--> 757         constant = diff.is_constant(simplify=False, failing_number=True)
    758 
    759         if constant is False:

~/.local/lib/python3.7/site-packages/sympy/core/expr.py in is_constant(self, *wrt, **flags)
    681                 except ZeroDivisionError:
    682                     b = None
--> 683                 if b is not None and b is not S.NaN and b.equals(a) is False:
    684                     return False
    685                 # try random real

~/.local/lib/python3.7/site-packages/sympy/core/expr.py in equals(self, other, failing_expression)
    745         # because if the expression ever goes to 0 then the subsequent
    746         # simplification steps that are done will be very fast.
--> 747         diff = factor_terms(simplify(self - other), radical=True)
    748 
    749         if not diff:

~/.local/lib/python3.7/site-packages/sympy/simplify/simplify.py in simplify(expr, ratio, measure, rational, inverse, doit, **kwargs)
    715         expr = nfloat(expr, exponent=False)
    716 
--> 717     return done(expr)
    718 
    719 

~/.local/lib/python3.7/site-packages/sympy/simplify/simplify.py in done(e)
    539 
    540     def done(e):
--> 541         rv = e.doit() if doit else e
    542         return shorter(rv, collect_abs(rv))
    543 

~/.local/lib/python3.7/site-packages/sympy/core/basic.py in doit(self, **hints)
   1689         if hints.get('deep', True):
   1690             terms = [term.doit(**hints) if isinstance(term, Basic) else term
-> 1691                                          for term in self.args]
   1692             return self.func(*terms)
   1693         else:

~/.local/lib/python3.7/site-packages/sympy/core/basic.py in <listcomp>(.0)
   1689         if hints.get('deep', True):
   1690             terms = [term.doit(**hints) if isinstance(term, Basic) else term
-> 1691                                          for term in self.args]
   1692             return self.func(*terms)
   1693         else:

~/.local/lib/python3.7/site-packages/sympy/core/basic.py in doit(self, **hints)
   1689         if hints.get('deep', True):
   1690             terms = [term.doit(**hints) if isinstance(term, Basic) else term
-> 1691                                          for term in self.args]
   1692             return self.func(*terms)
   1693         else:

~/.local/lib/python3.7/site-packages/sympy/core/basic.py in <listcomp>(.0)
   1689         if hints.get('deep', True):
   1690             terms = [term.doit(**hints) if isinstance(term, Basic) else term
-> 1691                                          for term in self.args]
   1692             return self.func(*terms)
   1693         else:

~/.local/lib/python3.7/site-packages/sympy/matrices/expressions/matexpr.py in doit(self, **kwargs)
    713         else:
    714             args = self.args
--> 715         return args[0][args[1], args[2]]
    716 
    717     @property

TypeError: 'Zero' object is not subscriptable
```
(same for matrices of size 3x4, 4x3) while the following just works

```
T_new = Matrix([symbols('a:3'), symbols('b:3'), symbols('c:3')])                                                             
T_new.nullspace()    
``` 
I did't have time to have deeper look at it. Maybe later today to find the reason for this.

I'm using the latest master (31e815f084dc22977c6a2222aa8d4f45bda17188).
