# 10127: Key error from evaluation of expression with float value in trignometric function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10127](https://github.com/sympy/sympy/issues/10127) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2015-11-09 |
| **Updated** | 2017-08-25 |

## Body

I posted about this on SO :  
http://stackoverflow.com/questions/33595476/key-error-while-performing-simplification-on-an-expression?noredirect=1#comment55003854_33595476

The following code

```
from sympy import cos,sin, simplify
from sympy.abc import u,v
expr = 0.0625*v**2*cos(0.5*u)**2 + (-0.25*v*sin(0.5*u)*sin(u) + (0.5*v*cos(0.5*u) + 1)*cos(u))**2 + (-0.25*v*sin(0.5*u)*cos(u) - (0.5*v*cos(0.5*u) + 1)*sin(u))**2
simplify(expr)
```

 generates the error : 

```
    /usr/local/lib/python2.7/dist-packages/sympy-0.7.7.dev0-py2.7.egg/sympy/simplify/fu.pyc in f(rv)
   1323                         key = cos(a*cc, evaluate=False)
   1324                         ccs.append(cc)
-> 1325                         take = min(coss[key], take or coss[key])
   1326                     # update exponent counts
   1327                     for i in range(k):

KeyError: cos(1.0*u)
```

The issue is resolved if rational expressions are used in the trigonometric functions.

