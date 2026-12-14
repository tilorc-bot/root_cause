# 11254: Integration of sech and csch functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11254](https://github.com/sympy/sympy/issues/11254) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-06-18 |
| **Updated** | 2022-06-23 |

## Body

Sympy does not evaluate the integrals involving the hyperbolic secant and hyperbolic cosecant functions when I try to do so.

```
In [1]: import sympy

In [2]: sympy.init_session()
IPython console for SymPy 1.0 (Python 3.5.1-64-bit) (ground types: gmpy)
...

In [3]: integrate(sech(x), (x, 0, 1))
Out [3]:
1
⌠          
⎮ sech(x) dx
⌡           
0

In [4]: integrate(sech(x)**2, x)
Out[4]: 
⌠            
⎮     2      
⎮ sech (x) dx
⌡        
```

The result is similar for `csch`.  However, `sinh`, `cosh`, `tanh`, and `coth` all evaluate as expected, so I can do

```
In [5]: integrate(1/cosh(x)**2, x)
Out[5]:
       ⎛x⎞  
 2⋅tanh⎜─⎟  
       ⎝2⎠  
────────────
    2⎛x⎞    
tanh ⎜─⎟ + 1
     ⎝2⎠    

In [6]: _.simplify()
Out [6]: tanh(x)
```

which is the result I expected for integrating `sech(x)**2`.  Is there a reason for this behavior?

