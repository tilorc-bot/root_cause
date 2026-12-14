# 27647: See "TypeError: expecting bool or Boolean, not `Piecewise ..." when plotting nested Piecewise function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27647](https://github.com/sympy/sympy/issues/27647) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-02-22 |
| **Updated** | 2025-02-23 |

## Body

I am trying to run the following program on Python 3.11 and sympy 1.13.3.
```py
from sympy import *

x = symbols('x')

f0 = x
f1 = Piecewise((f0, f0 > 0), (-f0, True))
f2 = Piecewise((f1, f1 > 2), (-f1, True))
f3 = Piecewise((f2, f2 > 4), (-f2, True))
f4 = Piecewise((f3, f3 > 6), (-f3, True))
f5 = Piecewise((f4, f4 > 8), (-f4, True))

print('f0: ' + str(f0))
plot(f0)
print('f1: ' + str(f1))
plot(f1)
print('f2: ' + str(f2))
plot(f2)
print('f3: ' + str(f3))
plot(f3)
print('f4: ' + str(f4))
plot(f4)
print('f5: ' + str(f5))
plot(f5)
```

However, when plotting `f4`, I see error
```
TypeError: expecting bool or Boolean, not `Piecewise((x > 2, x > 0), (x < -2, True))`.
```

Full output:
```
f0: x
     10 |                                                     ..
        |                                                  ...  
        |                                                ..     
        |                                             ...       
        |                                          ...          
        |                                        ..             
        |                                     ...               
        |                                  ...                  
        |                                ..                     
        |                             ...                       
      0 |--------------------------...--------------------------
        |                       ...                             
        |                     ..                                
        |                  ...                                  
        |               ...                                     
        |             ..                                        
        |          ...                                          
        |       ...                                             
        |     ..                                                
        |  ...                                                  
    -10 |_______________________________________________________
         -10                        0                          10
f1: Piecewise((x, x > 0), (-x, True))
     10 |\                                                     /
        | ..                                                 .. 
        |   \                                               /   
        |    \                                             /    
        |     ..                                         ..     
        |       \                                       /       
        |        \                                     /        
        |         ..                                 ..         
        |           \                               /           
        |            \                             /            
      5 |-------------..-------------------------..-------------
        |               \                       /               
        |                \                     /                
        |                 ..                 ..                 
        |                   \               /                   
        |                    \             /                    
        |                     ..         ..                     
        |                       \       /                       
        |                        \     /                        
        |                         .. ..                         
      0 |_______________________________________________________
         -10                        0                          10
f2: Piecewise((Piecewise((x, x > 0), (-x, True)), ITE(x > 0, x > 2, x < -2)), (-Piecewise((x, x > 0), (-x, True)), True))
     10 |\                                                     /
        | ..                                                 .. 
        |   ..                                             ..   
        |     \                                           /     
        |      ..                                       ..      
        |        \                                     /        
        |         ..                                 ..         
        |           ..                             ..           
        |             \                           /             
        |              ..                       ..              
      4 |----------------..-------------------..----------------
        |                  \                 /                  
        |                   ..             ..                   
        |                     .           .                     
        |                                                       
        |                                                       
        |                                                       
        |                          ...                          
        |                         /   \                         
        |                       ..     ..                       
     -2 |_______________________________________________________
         -10                        0                          10
f3: Piecewise((Piecewise((Piecewise((x, x > 0), (-x, True)), ITE(x > 0, x > 2, x < -2)), (-Piecewise((x, x > 0), (-x, True)), True)), ITE((x > 0) & ((x <= 0) | (x > 2)) & ((x > 0) | (x < -2)), x > 4, ITE((x > 0) | (x < -2), x < -4, x > 4))), (-Piecewise((Piecewise((x, x > 0), (-x, True)), ITE(x > 0, x > 2, x < -2)), (-Piecewise((x, x > 0), (-x, True)), True)), True))
     10 |\                                                     /
        | ..                                                 .. 
        |   ..                                             ..   
        |     ..                                         ..     
        |       ..                                     ..       
        |         ..                                 ..         
        |           ..                             ..           
        |             ..                         ..             
        |               ..                     ..               
        |                                                       
      3 |-------------------------------------------------------
        |                                                       
        |                      ..       ..                      
        |                        ..   ..                        
        |                          ...                          
        |                                                       
        |                                                       
        |                     .           .                     
        |                    /             \                    
        |                  ..               ..                  
     -4 |_______________________________________________________
         -10                        0                          10
f4: Piecewise((Piecewise((Piecewise((Piecewise((x, x > 0), (-x, True)), ITE(x > 0, x > 2, x < -2)), (-Piecewise((x, x > 0), (-x, True)), True)), ITE((x > 0) & ((x <= 0) | (x > 2)) & ((x > 0) | (x < -2)), x > 4, ITE((x > 0) | (x < -2), x < -4, x > 4))), (-Piecewise((Piecewise((x, x > 0), (-x, True)), ITE(x > 0, x > 2, x < -2)), (-Piecewise((x, x > 0), (-x, True)), True)), True)), ITE((x > 0) & ITE(x > 0, x > 2, x < -2) & ((x >= -2) | (x > 0) | (x < -4)) & ((x <= 0) | (x <= 2) | (x > 4)) & ((x <= 0) | (x > 2) | (x < -4)) & ((x > 0) | (x > 4) | (x < -2)), x > 6, ITE(((x >= -2) | (x > 0) | (x < -4)) & ((x <= 0) | (x <= 2) | (x > 4)) & ((x <= 0) | (x > 2) | (x < -4)) & ((x > 0) | (x > 4) | (x < -2)) & ((x > 0) | ITE(x > 0, x > 2, x < -2)) & ((x >= -2) | (x > 0) | (x < -4) | ITE(x > 0, x > 2, x < -2)) & ((x <= 0) | (x <= 2) | (x > 4) | ITE(x > 0, x > 2, x < -2)) & ((x <= 0) | (x > 2) | (x < -4) | ITE(x > 0, x > 2, x < -2)) & ((x > 0) | (x > 4) | (x < -2) | ITE(x > 0, x > 2, x < -2)), x < -6, ITE(((x >= -2) | (x > 0) | (x < -4)) & ((x <= 0) | (x <= 2) | (x > 4)) & ((x <= 0) | (x > 2) | (x < -4)) & ((x > 0) | (x > 4) | (x < -2)), x > 6, ITE((x > 0) & ((x <= 0) | (x > 2)) & ((x > 0) | (x < -2)), x < -6, ITE((x > 0) | (x < -2), x > 6, x < -6)))))), (-Piecewise((Piecewise((Piecewise((x, x > 0), (-x, True)), ITE(x > 0, x > 2, x < -2)), (-Piecewise((x, x > 0), (-x, True)), True)), ITE((x > 0) & ((x <= 0) | (x > 2)) & ((x > 0) | (x < -2)), x > 4, ITE((x > 0) | (x < -2), x < -4, x > 4))), (-Piecewise((Piecewise((x, x > 0), (-x, True)), ITE(x > 0, x > 2, x < -2)), (-Piecewise((x, x > 0), (-x, True)), True)), True)), True))
Traceback (most recent call last):
  File "a.py", line 21, in <module>
    plot(f4)
  File "venv/lib/python3.11/site-packages/sympy/plotting/plot.py", line 419, in plot
    plots.show()
  File "venv/lib/python3.11/site-packages/sympy/plotting/backends/textbackend/text.py", line 21, in show
    textplot(ser.expr, ser.start, ser.end)
  File "venv/lib/python3.11/site-packages/sympy/plotting/textplot.py", line 167, in textplot
    for line in textplot_str(expr, a, b, W, H):
  File "venv/lib/python3.11/site-packages/sympy/plotting/textplot.py", line 52, in textplot_str
    f = lambdify([x], expr)
        ^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/utilities/lambdify.py", line 880, in lambdify
    funcstr = funcprinter.doprint(funcname, iterable_args, _expr, cses=cses)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/utilities/lambdify.py", line 1171, in doprint
    str_expr = _recursive_to_string(self._exprrepr, expr)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/utilities/lambdify.py", line 966, in _recursive_to_string
    return doprint(arg)
           ^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/printing/codeprinter.py", line 172, in doprint
    lines = self._print(expr).splitlines()
            ^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/printing/printer.py", line 331, in _print
    return printmethod(expr, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/printing/pycode.py", line 218, in _print_Piecewise
    result.append(self._print(c))
                  ^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/printing/printer.py", line 331, in _print
    return printmethod(expr, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/printing/pycode.py", line 247, in _print_ITE
    return self._print(expr.rewrite(Piecewise))
                       ^^^^^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/core/basic.py", line 2064, in rewrite
    return self._rewrite(pattern, rule, method, **hints)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/core/basic.py", line 2069, in _rewrite
    args = [a._rewrite(pattern, rule, method, **hints)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/core/basic.py", line 2069, in <listcomp>
    args = [a._rewrite(pattern, rule, method, **hints)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/core/basic.py", line 2083, in _rewrite
    return self.func(*args)
           ^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/core/operations.py", line 513, in __new__
    _args = frozenset(cls._new_args_filter(args))
                      ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/logic/boolalg.py", line 578, in _new_args_filter
    args = BooleanFunction.binary_check_and_simplify(*args)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/logic/boolalg.py", line 485, in binary_check_and_simplify
    return [as_Boolean(i) for i in args]
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/logic/boolalg.py", line 485, in <listcomp>
    return [as_Boolean(i) for i in args]
            ^^^^^^^^^^^^^
  File "venv/lib/python3.11/site-packages/sympy/logic/boolalg.py", line 61, in as_Boolean
    raise TypeError('expecting bool or Boolean, not `%s`.' % e)
TypeError: expecting bool or Boolean, not `Piecewise((x > 2, x > 0), (x < -2, True))`.
```
