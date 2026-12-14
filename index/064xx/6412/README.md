# 6412: Function class violates Liskov substitution principle

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6412](https://github.com/sympy/sympy/issues/6412) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2012-06-29 |
| **Updated** | 2019-04-21 |

## Body

```
>>> import sympy
>>> a = sympy.Function('a')
>>> a(5)
a(5)
>>> class FooFunction(sympy.Function):
...   pass
... 
>>> b = FooFunction('b')
>>> b(5)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'FooFunction' object is not callable

Why is a callable but b isn't?
```

Original issue for #6412: http://code.google.com/p/sympy/issues/detail?id=3313
Original author: https://code.google.com/u/laurence.gonsalves/

