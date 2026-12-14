# 18432: numba jit cache=True on lambdified sympy expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18432](https://github.com/sympy/sympy/issues/18432) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2020-01-22 |
| **Updated** | 2020-01-25 |

## Body

I am evaluating a big sympy generated expression to solve and ODE. I have been able to accelerate it by applying numba.jit to the lambdified expression. However, as the the compilation of the expression takes a long time I wanted to cache the jitted function. Unfortunately, this step returns an error.

A minimal working example is:

```python
from sympy import symbols, lambdify, sqrt
import numpy as np
from numba import jit


x, y = symbols('x y')

expr = sqrt(x**2 + y**2)

print("Evaluated expression: {}".format(expr))

fun = lambdify((x, y), expr, modules='numpy', dummify=False)

fun_jit = jit(fun, nopython=True)  # works
# fun_jit = jit(fun, nopython=True, cache=True)  # does not work

N = 10000
x, y = np.linspace(0, 100, N), np.linspace(0, 100,  N)

print('lambdify')
fun(x, y)
print('jitted lambdify')
fun_jit(x, y)
```

The error returned is

```
Traceback (most recent call last):
  File "C:\Users\xxx\user_programs\miniconda3\envs\py36_64\lib\site-packages\IPython\core\interactiveshell.py", line 3296, in run_code
    exec(code_obj, self.user_global_ns, self.user_ns)
  File "<ipython-input-15-0a062e456430>", line 1, in <module>
    fun_jit = jit(fun, nopython=True, cache=True)
  File "C:\Users\xxx\user_programs\miniconda3\envs\py36_64\lib\site-packages\numba\decorators.py", line 161, in jit
    return wrapper(pyfunc)
  File "C:\Users\xxx\user_programs\miniconda3\envs\py36_64\lib\site-packages\numba\decorators.py", line 179, in wrapper
    disp.enable_caching()
  File "C:\Users\xxx\user_programs\miniconda3\envs\py36_64\lib\site-packages\numba\dispatcher.py", line 571, in enable_caching
    self._cache = FunctionCache(self.py_func)
  File "C:\Users\xxx\user_programs\miniconda3\envs\py36_64\lib\site-packages\numba\caching.py", line 614, in __init__
    self._impl = self._impl_class(py_func)
  File "C:\Users\xxx\user_programs\miniconda3\envs\py36_64\lib\site-packages\numba\caching.py", line 349, in __init__
    "for file %r" % (qualname, source_path))
RuntimeError: cannot cache function '_lambdifygenerated': no locator available for file '<lambdifygenerated-6>'
```

Maybe this is more a numba issue, but as I have seen some other lambdify + numba issues here I decided to ask you.
