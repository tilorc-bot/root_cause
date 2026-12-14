# 20881: Finding the maximum or minimum of a piecewise function fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20881](https://github.com/sympy/sympy/issues/20881) |
| **State** | open |
| **Labels** | `calculus`, `functions.elementary.piecewise` |
| **Opened** | 2021-01-31 |
| **Updated** | 2023-04-20 |

## Body

SymPy 1.8.dev (Python 3.8.5-64-bit).

If we try to find the maximum or minimum of a piecewise function, the error "TypeError: expecting Expr but got: `ExprCondPair`" is thrown.  This is presumably because each piece of a piecewise function is not an expression, but a pair consisting of an expression and a condition.  Examples follow.

```
In [19]: maximum(diff(Min(x,S(1)/2)).rewrite(Piecewise),x,Interval(0,1)) 
    ...:                                                                        
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-19-e9adff4a42b6> in <module>
----> 1 maximum(diff(Min(x,S(1)/2)).rewrite(Piecewise),x,Interval(0,1))

~/sympy/sympy/calculus/util.py in maximum(f, symbol, domain)
    793             raise ValueError("Maximum value not defined for empty domain.")
    794 
--> 795         return function_range(f, symbol, domain).sup
    796     else:
    797         raise ValueError("%s is not a valid symbol." % symbol)

~/sympy/sympy/calculus/util.py in function_range(f, symbol, domain)
    144         return S.EmptySet
    145 
--> 146     period = periodicity(f, symbol)
    147     if period == S.Zero:
    148         # the expression is constant wrt symbol

~/sympy/sympy/calculus/util.py in periodicity(f, symbol, check)
    514     elif period is None:
    515         from sympy.solvers.decompogen import compogen
--> 516         g_s = decompogen(f, symbol)
    517         num_of_gs = len(g_s)
    518         if num_of_gs > 1:

~/sympy/sympy/solvers/decompogen.py in decompogen(f, symbol)
     45         if f.args[0] == symbol:
     46             return [f]
---> 47         result += [f.subs(f.args[0], symbol)] + decompogen(f.args[0], symbol)
     48         return result
     49 

~/sympy/sympy/solvers/decompogen.py in decompogen(f, symbol)
     35     f = sympify(f)
     36     if not isinstance(f, Expr) or isinstance(f, Relational):
---> 37         raise TypeError('expecting Expr but got: `%s`' % func_name(f))
     38     if symbol not in f.free_symbols:
     39         return [f]

TypeError: expecting Expr but got: `ExprCondPair`

In [20]: maximum(Min(x,S(1)/2).rewrite(Piecewise),x,Interval(0,1)) 
    ...:                                            

TypeError: expecting Expr but got: `ExprCondPair`

In [21]: minimum(diff(Min(x,S(1)/2)).rewrite(Piecewise),x,Interval(0,1)) 
    ...:                                                                        

TypeError: expecting Expr but got: `ExprCondPair`

In [22]: minimum(Min(x,S(1)/2).rewrite(Piecewise),x,Interval(0,1)) 

TypeError: expecting Expr but got: `ExprCondPair`

In [23]: maximum(Piecewise((2,x<1), (0, True)),x,Interval(0,1)) 
    ...:                                                                        

TypeError: expecting Expr but got: `ExprCondPair`

In [24]: minimum(Piecewise((2,x<1), (0, True)),x,Interval(0,1)) 
    ...:                                                                        


TypeError: expecting Expr but got: `ExprCondPair`

```

Note that the rewrite to Piecewise is an attempt to work around a separate issue with finding the maximum or minimum of `Min(x, S(1)/2)` or `diff(Min(x, S(1)/2))`, which throws different errors.

EDIT: Another example that `minimum` and `maximum` should take care of: `Min(x, 1-x)`.

