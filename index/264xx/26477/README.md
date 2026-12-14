# 26477: Error in integral result using hyper

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26477](https://github.com/sympy/sympy/issues/26477) |
| **State** | open |
| **Labels** | `integrals`, `integrals.meijerg` |
| **Opened** | 2024-04-08 |
| **Updated** | 2024-04-11 |

## Body

It seems that when computing the result of integrals that derive from the beta function, some unexpected factors appear :

```python
Python 3.11.7 (main, Dec 15 2023, 18:12:31) [GCC 11.2.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import sympy as sp
>>> sp.__version__
'1.12'
>>> x = sp.Symbol("x", positive=True)
>>> y = sp.Symbol("y", positive=True)
>>> z = sp.Symbol("z", real=True)
>>> i = sp.Integral(z**(x-1)*(1-z)**(y-1), (z, 0, 1)) # = beta(x, y) by definition
>>> i.doit()
gamma(x)*hyper((x, 1 - y), (x + 1,), 1)/gamma(x + 1)
>>> _.simplify()
gamma(x)*gamma(y)/gamma(x + y) # correct
>>> i = sp.Integral(z**(x+0.5-1)*(1-z)**(y-1), (z, 0, 1)) # = beta(x+0.5, y)
>>> i.doit().simplify()
(-1)**y*exp(I*pi*y)*gamma(y)*gamma(x + 0.5)/gamma(x + y + 0.5) # ???
>>> 
```

Notice that using a particular value for y can yield results that are not consistent with the previous calculation :
```python
>>> i = sp.Integral(z**(x-0.5)*sp.sqrt(1-z), (z, 0, 1)) # = beta(x+0.5, 1.5)
>>> i.doit().simplify()
-sqrt(pi)*gamma(x + 0.5)/(2*gamma(x + 2.0)) # only a sign error, recall gamma(3/2)=sqrt(pi)/2
```
