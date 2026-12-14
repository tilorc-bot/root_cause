# 16627: TypeError on Or.subs()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16627](https://github.com/sympy/sympy/issues/16627) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-04-11 |
| **Updated** | 2019-04-17 |

## Body

Hi,

I'm trying to substitute variables in a Boolean expression but it raises a `TypeError`. I have this error both in 1.3 and 1.4 version of Sympy.

Thanks for your help!
Franck

```python
In [1]: import sympy                                                            

In [2]: e = sympy.Symbol("spam") | sympy.Symbol("foo")                          

In [3]: e.subs("foo", "bar", simultaneous=True)                                 
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
~/.local/lib/python3.6/site-packages/sympy/core/cache.py in wrapper(*args, **kwargs)
     93                 try:
---> 94                     retval = cfunc(*args, **kwargs)
     95                 except TypeError:

~/.local/lib/python3.6/site-packages/sympy/core/basic.py in _subs(self, old, new, **hints)
   1110         if rv is None:
-> 1111             rv = fallback(self, old, new)
   1112         return rv

~/.local/lib/python3.6/site-packages/sympy/core/basic.py in fallback(self, old, new)
   1087             if hit:
-> 1088                 rv = self.func(*args)
   1089                 hack2 = hints.get('hack2', False)

~/.local/lib/python3.6/site-packages/sympy/core/operations.py in __new__(cls, *args, **options)
    412             # without having to sympify all values
--> 413             _args = frozenset(cls._new_args_filter(args))
    414         except ShortCircuit:

~/.local/lib/python3.6/site-packages/sympy/logic/boolalg.py in _new_args_filter(cls, args)
    774         rel = []
--> 775         args = BooleanFunction.binary_check_and_simplify(*args)
    776         for x in args:

~/.local/lib/python3.6/site-packages/sympy/logic/boolalg.py in binary_check_and_simplify(self, *args)
    449         from sympy.core.relational import Relational, Eq, Ne
--> 450         args = [as_Boolean(i) for i in args]
    451         bin = set().union(*[i.binary_symbols for i in args])

~/.local/lib/python3.6/site-packages/sympy/logic/boolalg.py in <listcomp>(.0)
    449         from sympy.core.relational import Relational, Eq, Ne
--> 450         args = [as_Boolean(i) for i in args]
    451         bin = set().union(*[i.binary_symbols for i in args])

~/.local/lib/python3.6/site-packages/sympy/logic/boolalg.py in as_Boolean(e)
     52         return e
---> 53     raise TypeError('expecting bool or Boolean, not `%s`.' % e)
     54 

TypeError: expecting bool or Boolean, not `_Dummy_19*_Dummy_20`.

During handling of the above exception, another exception occurred:

TypeError                                 Traceback (most recent call last)
<ipython-input-3-a3f29c4f1997> in <module>
----> 1 e.subs("foo", "bar", simultaneous=True)

~/.local/lib/python3.6/site-packages/sympy/core/basic.py in subs(self, *args, **kwargs)
    986                 # in things like Derivative(f(x, y), x) in which x
    987                 # is both free and bound
--> 988                 rv = rv._subs(old, d*m, **kwargs)
    989                 if not isinstance(rv, Basic):
    990                     break

~/.local/lib/python3.6/site-packages/sympy/core/cache.py in wrapper(*args, **kwargs)
     94                     retval = cfunc(*args, **kwargs)
     95                 except TypeError:
---> 96                     retval = func(*args, **kwargs)
     97                 return retval
     98 

~/.local/lib/python3.6/site-packages/sympy/core/basic.py in _subs(self, old, new, **hints)
   1109         rv = self._eval_subs(old, new)
   1110         if rv is None:
-> 1111             rv = fallback(self, old, new)
   1112         return rv
   1113 

~/.local/lib/python3.6/site-packages/sympy/core/basic.py in fallback(self, old, new)
   1086                     args[i] = arg
   1087             if hit:
-> 1088                 rv = self.func(*args)
   1089                 hack2 = hints.get('hack2', False)
   1090                 if hack2 and self.is_Mul and not rv.is_Mul:  # 2-arg hack

~/.local/lib/python3.6/site-packages/sympy/core/operations.py in __new__(cls, *args, **options)
    411             # is done so short-circuiting can be done
    412             # without having to sympify all values
--> 413             _args = frozenset(cls._new_args_filter(args))
    414         except ShortCircuit:
    415             return sympify(cls.zero)

~/.local/lib/python3.6/site-packages/sympy/logic/boolalg.py in _new_args_filter(cls, args)
    773         newargs = []
    774         rel = []
--> 775         args = BooleanFunction.binary_check_and_simplify(*args)
    776         for x in args:
    777             if x.is_Relational:

~/.local/lib/python3.6/site-packages/sympy/logic/boolalg.py in binary_check_and_simplify(self, *args)
    448     def binary_check_and_simplify(self, *args):
    449         from sympy.core.relational import Relational, Eq, Ne
--> 450         args = [as_Boolean(i) for i in args]
    451         bin = set().union(*[i.binary_symbols for i in args])
    452         rel = set().union(*[i.atoms(Relational) for i in args])

~/.local/lib/python3.6/site-packages/sympy/logic/boolalg.py in <listcomp>(.0)
    448     def binary_check_and_simplify(self, *args):
    449         from sympy.core.relational import Relational, Eq, Ne
--> 450         args = [as_Boolean(i) for i in args]
    451         bin = set().union(*[i.binary_symbols for i in args])
    452         rel = set().union(*[i.atoms(Relational) for i in args])

~/.local/lib/python3.6/site-packages/sympy/logic/boolalg.py in as_Boolean(e)
     51     if isinstance(e, Boolean):
     52         return e
---> 53     raise TypeError('expecting bool or Boolean, not `%s`.' % e)
     54 
     55 

TypeError: expecting bool or Boolean, not `_Dummy_19*_Dummy_20`.
```
