# 22779: Str of Str

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22779](https://github.com/sympy/sympy/issues/22779) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2022-01-01 |
| **Updated** | 2022-01-04 |

## Body

Currently `Str(Str('aa'))` is giving an error. 

```
Traceback (most recent call last):

  File "C:\Users\Oscar\AppData\Local\Temp/ipykernel_23444/2478101654.py", line 1, in <module>
    Str(Str("aa"))

  File "C:\Users\Oscar\sympy\sympy\core\symbol.py", line 37, in __new__
    raise TypeError("name should be a string, not %s" % repr(type(name)))

TypeError: name should be a string, not <class 'sympy.core.symbol.Str'>
```

Is that the idea or should one be able to do this?

The rationale to allow it is that `Str` is the "sympified" version of a string and if one would like to pass already sympified objects so (although it is not the result of `sympify` it is the correct way to store a string).

Compare with `Integer(Integer(1))`.
