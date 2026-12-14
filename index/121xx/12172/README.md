# 12172: FallingFactorial ufuncify autowrap error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12172](https://github.com/sympy/sympy/issues/12172) |
| **State** | open |
| **Labels** | `codegen`, `utilities.autowrap` |
| **Opened** | 2017-02-13 |
| **Updated** | 2019-03-13 |

## Body

Trying to ufuncify the FallingFactorial function:
Sympy 1.0
Python 2.7

Seems there is a problem with the autowrap code?


```
from sympy.functions.combinatorial.factorials import FallingFactorial
from sympy.utilities.autowrap import ufuncify
from sympy.abc import A,B
FF = ufuncify((A,B), FallingFactorial(A,B))
```

Gives the error:
```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/data/home/person/venv/local/lib/python2.7/site-packages/sympy/core/cache.py", line 93, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/data/home/person/venv/local/lib/python2.7/site-packages/sympy/core/compatibility.py", line 899, in wrapper
    result = user_function(*args, **kwds)
  File "/data/home/person/venv/local/lib/python2.7/site-packages/sympy/utilities/autowrap.py", line 888, in ufuncify
    return code_wrapper.wrap_code(routine, helpers=helps)
  File "/data/home/person/venv/local/lib/python2.7/site-packages/sympy/utilities/autowrap.py", line 145, in wrap_code
    mod = __import__(self.module_name)
ImportError: ./wrapper_module_0.so: undefined symbol: FallingFactorial
```


Or in another environment, with Sympy 0.7.4.1, gives the similar error:
```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python2.7/dist-packages/sympy/utilities/autowrap.py", line 486, in ufuncify
    return autowrap(C.Equality(y[i], f(*args)), **kwargs)
  File "/usr/lib/python2.7/dist-packages/sympy/utilities/autowrap.py", line 404, in autowrap
    return code_wrapper.wrap_code(routine, helpers=helps)
  File "/usr/lib/python2.7/dist-packages/sympy/utilities/autowrap.py", line 141, in wrap_code
    mod = __import__(self.module_name)
ImportError: ./wrapper_module_0.so: undefined symbol: fallingfactorial_
```
