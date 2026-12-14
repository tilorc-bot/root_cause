# 19220: TypeError when substituting for an undefined function in an integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19220](https://github.com/sympy/sympy/issues/19220) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-04-28 |
| **Updated** | 2020-05-02 |

## Body

This works:
```julia
In [1]: f(t)                                                                                                                                                  
Out[1]: f(t)

In [2]: f(t).subs(f, g)                                                                                                                                       
Out[2]: g(t)
```
This leads to an error though because `g` is a class and `args` is a property attribute on `g`:
```julia
In [3]: Integral(f(t), (t, 0, 1))                                                                                                                             
Out[3]: 
1        
⌠        
⎮ f(t) dt
⌡        
0        

In [4]: Integral(f(t), (t, 0, 1)).subs(f, g)                                                                                                                  
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<ipython-input-4-6659d943b434> in <module>
----> 1 Integral(f(t), (t, 0, 1)).subs(f, g)

~/current/sympy/sympy/sympy/core/basic.py in subs(self, *args, **kwargs)
    969             rv = self
    970             for old, new in sequence:
--> 971                 rv = rv._subs(old, new, **kwargs)
    972                 if not isinstance(rv, Basic):
    973                     break

~/current/sympy/sympy/sympy/core/basic.py in _subs(self, old, new, **hints)
   1081             return new
   1082 
-> 1083         rv = self._eval_subs(old, new)
   1084         if rv is None:
   1085             rv = fallback(self, old, new)

~/current/sympy/sympy/sympy/concrete/expr_with_limits.py in _eval_subs(self, old, new)
    356             if isinstance(old, AppliedUndef) or isinstance(old, UndefinedFunction):
    357                 sy2 = set(self.variables).intersection(set(new.atoms(Symbol)))
--> 358                 sy1 = set(self.variables).intersection(set(old.args))
    359                 if not sy2.issubset(sy1):
    360                     raise ValueError(

TypeError: 'property' object is not iterable
```
