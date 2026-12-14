# 6101: Error in textplot

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6101](https://github.com/sympy/sympy/issues/6101) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `plotting` |
| **Opened** | 2012-01-16 |
| **Updated** | 2021-11-19 |

## Body

```
In [4]: textplot(t/(t-1), 0-20, 20)

     12 |                                                        
        |                                                        
        |                                                        
        |                                                        
        |                                                        
        |                                                        
        |                                                        
        |                                                        
5.71429 | -------------------------------------------------------
        |                                                        
        |                                                        
        |                                                        
        |                                                        
        |                                                        
        |                               ..                       
        | .....................           .......................
        |                      .......                           
-0.5714 |                             .                          
          -20                    0                          20

In [5]: textplot(t/(t-1), 0-20, 20, 200, 100)
---------------------------------------------------------------------------
ZeroDivisionError                         Traceback (most recent call last)

/srv/kontrolnaya-rabota_ru/<ipython console> in <module>()

/srv/kontrolnaya-rabota_ru/env/src/sympy/sympy/plotting/textplot.pyc in textplot(expr, a, b, W, H)
     25     for x in range(W):
     26         try:
---> 27             y[x] = f(a+(b-a)/float(W)*x)
     28         except TypeError:
     29             y[x] = 0

/usr/lib/pymodules/python2.7/numpy/__init__.pyc in <lambda>(t)

ZeroDivisionError: float division by zero
```

Original issue for #6101: http://code.google.com/p/sympy/issues/detail?id=3002
Original author: https://code.google.com/u/112786146078013975159/

