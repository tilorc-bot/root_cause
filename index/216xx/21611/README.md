# 21611: lambdify of fct using Min doesn't work as expected

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21611](https://github.com/sympy/sympy/issues/21611) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2021-06-13 |
| **Updated** | 2021-06-13 |

## Body

Hello,

I'm not sure if I'm misusing sympy or if it is an actual bug but I'm getting an error when I try to use lambdify with numpy.

After doing some calculations, I end up having the following expression:
![image](https://user-images.githubusercontent.com/13124500/121820980-c8587100-cc63-11eb-8ea0-3f7647dd6b32.png)
When I try to lambdify it and to use the result, numpy yells at me.
```Python
from sympy import *
import numpy as  np

z = symbols("z")
expr = Piecewise((0, z < 0), (18.2*z+4.2*Min(60.3,z)**2-18.2*Min(45.3,z), True))
print(latex(expr))
expr
f = lambdify(z, expr, "numpy")
t_num = np.linspace(0,120,1000)
f(t_num)
````
When I execute that, I get the following:
```
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-14-7f795736e9d7> in <module>
      8 f = lambdify(z, expr, "numpy")
      9 t_num = np.linspace(0,120,1000)
---> 10 f(t_num)

<lambdifygenerated-9> in _lambdifygenerated(z)
      1 def _lambdifygenerated(z):
----> 2     return (select([less(z, 0),True], [0,18.2*z - 18.2*amin((45.3,z), axis=0) + 4.2*amin((60.3,z), axis=0)**2], default=nan))

<__array_function__ internals> in amin(*args, **kwargs)

~/.virtualenvs/sympy/lib/python3.9/site-packages/numpy/core/fromnumeric.py in amin(a, axis, out, keepdims, initial, where)
   2856     6
   2857     """
-> 2858     return _wrapreduction(a, np.minimum, 'min', axis, None, out,
   2859                           keepdims=keepdims, initial=initial, where=where)
   2860 

~/.virtualenvs/sympy/lib/python3.9/site-packages/numpy/core/fromnumeric.py in _wrapreduction(obj, ufunc, method, axis, dtype, out, **kwargs)
     85                 return reduction(axis=axis, out=out, **passkwargs)
     86 
---> 87     return ufunc.reduce(obj, axis, dtype, out, **passkwargs)
     88 
     89 

ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()
```

I tried a simpler expression and the problem seems to come from Min:
```Python
min_expr = Min(50,z)
g=lambdify(z, min_expr, "numpy")
g(t_num)
```

Same results:
```
/home/nicolas/.virtualenvs/sympy/lib/python3.9/site-packages/numpy/core/fromnumeric.py:87: VisibleDeprecationWarning: Creating an ndarray from ragged nested sequences (which is a list-or-tuple of lists-or-tuples-or ndarrays with different lengths or shapes) is deprecated. If you meant to do this, you must specify 'dtype=object' when creating the ndarray.
  return ufunc.reduce(obj, axis, dtype, out, **passkwargs)
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-26-6796b872a5c9> in <module>
----> 1 g(t_num)

<lambdifygenerated-14> in _lambdifygenerated(z)
      1 def _lambdifygenerated(z):
----> 2     return (amin((50,z), axis=0))

<__array_function__ internals> in amin(*args, **kwargs)

~/.virtualenvs/sympy/lib/python3.9/site-packages/numpy/core/fromnumeric.py in amin(a, axis, out, keepdims, initial, where)
   2856     6
   2857     """
-> 2858     return _wrapreduction(a, np.minimum, 'min', axis, None, out,
   2859                           keepdims=keepdims, initial=initial, where=where)
   2860 

~/.virtualenvs/sympy/lib/python3.9/site-packages/numpy/core/fromnumeric.py in _wrapreduction(obj, ufunc, method, axis, dtype, out, **kwargs)
     85                 return reduction(axis=axis, out=out, **passkwargs)
     86 
---> 87     return ufunc.reduce(obj, axis, dtype, out, **passkwargs)
     88 
     89 

ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()
```

I'm using Python 3.9 with the following version of Sympy/Numpy:
numpy               1.20.3
sympy               1.8

Can you help me?

Thanks,

-- 
Nicolas
