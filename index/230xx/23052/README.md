# 23052: limitations with overloaded round function - throws TypeError with Symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23052](https://github.com/sympy/sympy/issues/23052) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2022-02-09 |
| **Updated** | 2024-09-26 |

## Body

It appears that rather than a native SymPy round() function, SymPy overloads the native Python round() function so that it accepts and returns Sympy number types.  In the 1.9 documentation I find this:

> Notes
> 
> The Python round function uses the SymPy round method so it will always return a SymPy number (not a Python float or int):
> 
> Run code block in SymPy Live
> isinstance(round(S(123), -2), Number)
> True

This seems to work as advertised, but with significant limitations.  Round will not accept Symbols, unlike floor() and ceiling():
```
>>> x = Symbol('x')
>>> round(x)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/tkm/Library/Python/3.8/lib/python/site-packages/sympy/core/expr.py", line 3763, in round
    raise TypeError("can't round symbolic expression")
TypeError: can't round symbolic expression
>>> floor(x)
floor(x)
>>> 
```

As a result of the above, round can't be used in processing expressions when given symbolic arguments:
```
>>> simplify(floor(x+x) - floor(2*x))
0
>>> simplify(round(x+x) - round(2*x))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/tkm/Library/Python/3.8/lib/python/site-packages/sympy/core/expr.py", line 3763, in round
    raise TypeError("can't round symbolic expression")
TypeError: can't round symbolic expression
```

It would seem easy enough to derive a SymPy-native round function from the RoundFunction base class, similar to floor and ceiling.  I wrote one that will probably work for my purposes, but I'm not well-versed in the SymPy internals enough to write a complete function.
