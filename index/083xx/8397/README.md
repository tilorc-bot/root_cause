# 8397: -x + 1 == -x - 1 and -x == -x and KeyError on nsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8397](https://github.com/sympy/sympy/issues/8397) |
| **State** | open |
| **Labels** | `solvers.nsolve` |
| **Opened** | 2014-11-06 |
| **Updated** | 2025-02-06 |

## Body

``` python
In [14]: eq = Eq(-x, -x)

In [15]: eq
Out[15]: True

In [16]: isinstance(eq, boolalg.BooleanAtom)
Out[16]: True
```

but

``` python
In [17]: eq = Eq(-x - 1, -x + 1)

In [18]: eq
Out[18]: -x - 1 == -x + 1
```

but

``` python
In [13]: eq = Eq(-1, 1)

In [14]: eq
Out[14]: False

In [15]: isinstance(eq, boolalg.BooleanAtom)
Out[15]: True
```

and exception

``` python
In [19]: nsolve(Eq(-x - 1, -x + 1), 10)
---------------------------------------------------------------------------
KeyError                                  Traceback (most recent call last)
python2.7/site-packages/django/core/management/commands/shell.pyc in <module>()
----> 1 nsolve(eq, 10)

sympy/solvers/solvers.pyc in nsolve(*args, **kwargs)
   2469         syms = f.free_symbols
   2470         if fargs is None:
-> 2471             fargs = syms.copy().pop()
   2472         if not (len(syms) == 1 and (fargs in syms or fargs[0] in syms)):
   2473             raise ValueError(filldedent('''

KeyError: 'pop from an empty set'
```

