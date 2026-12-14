# 14733: Solving for an inverse of a Piecewise by sympy.solve produces unordered list of Piecewise's

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14733](https://github.com/sympy/sympy/issues/14733) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `solvers.solve` |
| **Opened** | 2018-05-22 |
| **Updated** | 2019-08-20 |

## Body

Opening an issue as suggested by @asmeurer under my post on SO: [How to get sorted ExprCondPair's in a Piecewise function that was obtained from solving another Piecewise function?](https://stackoverflow.com/questions/50428912/how-to-get-sorted-exprcondpairs-in-a-piecewise-function-that-was-obtained-from)  

```python
In [1]: import sympy as sym

In [2]: sym.__version__
Out[2]: '1.1.1'

In [3]: x, y = sym.symbols(['x', 'y'])

In [4]: cdf = sym.Piecewise((0, y < 4.3), 
   ...:                     (y - 4.3, y < 12.9), 
   ...:                     (5*y - 55.9, y <= 13.5), 
   ...:                     (11.6, True))

In [5]: eq = sym.Eq(x, cdf)

In [6]: sym.solve(eq, y, rational=False)  # calculating an inverse
Out[6]: [Piecewise((x/5 + 11.18, x/5 + 11.18 <= 13.5), (nan, True)), 
         Piecewise((x + 4.3, x + 4.3 < 12.9), (nan, True))]
```  

Expected result would be a single Piecewise function with ordered ExprCondPair's.  
Something like this probably:  
```python
Piecewise((nan, x < 0.),
          (x + 4.3, x + 4.3 < 12.9), 
          (x/5 + 11.18, x/5 + 11.18 <= 13.5),
          (nan, True))
```  
Not sure about `nan` parts though.
