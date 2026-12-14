# 13192: CSE crashes when combining matrix and matrix symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13192](https://github.com/sympy/sympy/issues/13192) |
| **State** | open |
| **Labels** | `matrices.expressions`, `simplify` |
| **Opened** | 2017-08-24 |
| **Updated** | 2019-02-28 |

## Body

A fairly simple example can cause a crash from CSE.
```
In [4]: x = Matrix(MatrixSymbol('x',2,1))
   ...: K = MatrixSymbol('K',2,1)
   ...: cse(x+K)
   ...: 
```

I have attached the error below. I've managed to track it down to this command https://github.com/sympy/sympy/blob/master/sympy/simplify/cse_main.py#L346

Where it ends up creating an sympy.matrices.immutable.ImmutableDenseMatrix and then expands the parameter list (which in this this is [x[0, 0], x[1, 0]]). So it should not have a star before the arg list in this case.

I don't understand CSE well enough to get the best solution.
```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-4-06183633e2a5> in <module>()
      1 x = Matrix(MatrixSymbol('x',2,1))
      2 K = MatrixSymbol('K',2,1)
----> 3 cse(x+K)

~/python/sympy/sympy/simplify/cse_main.py in cse(exprs, symbols, optimizations, postprocess, order, ignore)
    531     # Main CSE algorithm.
    532     replacements, reduced_exprs = tree_cse(reduced_exprs, symbols, opt_subs,
--> 533                                            order, ignore)
    534 
    535     # Postprocess the expressions to return the expressions to canonical form.

~/python/sympy/sympy/simplify/cse_main.py in tree_cse(exprs, symbols, opt_subs, order, ignore)
    395     for e in exprs:
    396         if isinstance(e, Basic):
--> 397             reduced_e = _rebuild(e)
    398         else:
    399             reduced_e = e

~/python/sympy/sympy/simplify/cse_main.py in _rebuild(expr)
    369             args = expr.args
    370 
--> 371         new_args = list(map(_rebuild, args))
    372         if new_args != args:
    373             new_expr = expr.func(*new_args)

~/python/sympy/sympy/simplify/cse_main.py in _rebuild(expr)
    344         if iterable(expr):
    345             new_args = [_rebuild(arg) for arg in expr]
--> 346             return expr.func(*new_args)
    347 
    348         if expr in subs:

~/python/sympy/sympy/matrices/immutable.py in __new__(cls, *args, **kwargs)
     40 
     41     def __new__(cls, *args, **kwargs):
---> 42         return cls._new(*args, **kwargs)
     43 
     44     __hash__ = MatrixExpr.__hash__

~/python/sympy/sympy/matrices/immutable.py in _new(cls, *args, **kwargs)
     53             rows, cols, flat_list = args
     54         else:
---> 55             rows, cols, flat_list = cls._handle_creation_inputs(*args, **kwargs)
     56             flat_list = list(flat_list) # create a shallow copy
     57         rows = Integer(rows)

~/python/sympy/sympy/matrices/matrices.py in _handle_creation_inputs(cls, *args, **kwargs)
   2057 
   2058         if flat_list is None:
-> 2059             raise TypeError("Data type not understood")
   2060 
   2061         return rows, cols, flat_list

TypeError: Data type not understood
```
