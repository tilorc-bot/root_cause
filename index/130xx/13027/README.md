# 13027: Lambdify with `modules='numpy'` fails when `auto_int_to_Integer=True`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13027](https://github.com/sympy/sympy/issues/13027) |
| **State** | open |
| **Labels** | `SymPy Live`, `utilities.lambdify` |
| **Opened** | 2017-07-22 |
| **Updated** | 2019-03-05 |

## Body

Every input in the `sympy-live` shell is processed using `int_to_Integer` (converts Python `int` to sympy `Integer`s) because this makes it much nicer. Not sure but maybe some of the example in the docs also assume this behaviour.

While trying to understand some bugs in `sympy-live` related to `numpy`-lambdification, I was able to isolate the following bug that appears to exist in `sympy` (1.1 and 1.1.1rc1).

To reproduce, `pip install sympy numpy` then run
```
import numpy
import sympy
sympy.init_session(auto_int_to_Integer=True)
print 'using sympy', sympy.__version__, 'and numpy', numpy.__version__
```
wait a second then run
```
x = sympy.symbols('x')
expr = sympy.sin(x)
f = sympy.lambdify(x, expr, "numpy")
a = 3
print( f(3) )
```

This results in 
```
using sympy 1.1 and numpy 1.13.1
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-2-a8c650daaf7d> in <module>()
      3 f =sympy .lambdify (x ,expr ,"numpy")
      4 a =Integer (3 )
----> 5 print (f (Integer (3 )))

/int_to_Int_lambdify_bug/venv/lib/python2.7/site-packages/sympy/utilities/lambdify.pyc in wrapper(*argsx, **kwargsx)
    439             @wraps(funcarg)
    440             def wrapper(*argsx, **kwargsx):
--> 441                 return funcarg(*[namespace['asarray'](i) for i in argsx], **kwargsx)
    442             return wrapper
    443         func = array_wrap(func)

/int_to_Int_lambdify_bug/venv/lib/python2.7/site-packages/numpy/__init__.pyc in <lambda>(_Dummy_140)
AttributeError: 'Integer' object has no attribute 'sin'
```



I saw there is some work on `lambdify`-related work in `1.1.1`  so I tried that too using

```
pip install git+git://github.com/sympy/sympy.git@1.1.1#egg=sympy
```
and running the same code as above produced
```
using sympy 1.1.1rc1 and numpy 1.13.1

In [2]: x = sympy.symbols('x')
   ...: expr = sympy.sin(x)
   ...: f = sympy.lambdify(x, expr, "numpy")
   ...: a = 3
   ...: print( f(3) )
   ...:
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-2-a8c650daaf7d> in <module>()
      3 f =sympy .lambdify (x ,expr ,"numpy")
      4 a =Integer (3 )
----> 5 print (f (Integer (3 )))

/int_to_Int_lambdify_bug/venv/lib/python2.7/site-packages/sympy/utilities/lambdify.pyc in wrapper(*argsx, **kwargsx)
    442                 newargs = [asarray(i) if isinstance(i, integer_types + (float,
    443                     complex)) else i for i in argsx]
--> 444                 return funcarg(*newargs, **kwargsx)
    445             return wrapper
    446         func = array_wrap(func)

/int_to_Int_lambdify_bug/venv/lib/python2.7/site-packages/numpy/__init__.pyc in <lambda>(_Dummy_140)
AttributeError: 'Integer' object has no attribute 'sin'
```


