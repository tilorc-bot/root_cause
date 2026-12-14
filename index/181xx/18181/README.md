# 18181: Implementing methods like .factor on non-Expr types

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18181](https://github.com/sympy/sympy/issues/18181) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-12-30 |
| **Updated** | 2020-01-05 |

## Body

While working on a fix for #4986 I've opened #18053 which makes `Relational` not a subclass of `Expr`. I've also been working on a new `Equation` class (not pushed). There is something that I am finding problematic here which is also related to #18064 

The problem is that there are various methods that are expected to be found on different objects like `.expand`, `.integrate`, `.evalf`, `.simplify` and so on. For subclasses of `Expr` these methods can be inherited and don't need to be provided. However many of these methods make sense for non-`Expr` classes that have `Expr` args and such classes need to provide their own implementations of each with the result that support is patchy:
```python
>>> from sympy import *
>>> init_printing()
>>> from sympy.abc import x
>>> S = FiniteSet(pi, (x-1)**2, x**2-1, cos(x)**2+sin(x)**2-1)
>>> S
⎧          2   2         2         2       ⎫
⎨π, (x - 1) , x  - 1, sin (x) + cos (x) - 1⎬
⎩                                          ⎭
>>> S.evalf()
⎧                           2   2           2         2         ⎫
⎨3.14159265358979, (x - 1.0) , x  - 1.0, sin (x) + cos (x) - 1.0⎬
⎩                                                               ⎭
>>> S.factor()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: 'FiniteSet' object has no attribute 'factor'
>>> factor(S)
⎧                           2     2         2       ⎫
⎨π, (x - 1)⋅(x + 1), (x - 1) , sin (x) + cos (x) - 1⎬
⎩                                                   ⎭
>>> expand(S)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/enojb/current/sympy/sympy/sympy/core/function.py", line 2778, in expand
    return sympify(e).expand(deep=deep, modulus=modulus, **hints)
AttributeError: 'FiniteSet' object has no attribute 'expand'
>>> trigsimp(S)
⎧             2   2    ⎫
⎨0, π, (x - 1) , x  - 1⎬
⎩                      ⎭
>>> simplify(S)
⎧          2   2         2         2       ⎫
⎨π, (x - 1) , x  - 1, sin (x) + cos (x) - 1⎬
⎩                                          ⎭
>>> S.simplify()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
AttributeError: 'FiniteSet' object has no attribute 'simplify'
```

## 1. Mixin for Expr-type methods

There should be a mixin that can provide the relevant methods `evalf`, `expand` etc that make sense for any object that has `Expr` args so that it isn't necessary for each class that should have these to redefine them.

## 2. Clarify relationship between methods and functions

Many of these methods have associated functions (e.g. `simplify(obj)` and `obj.simplify()`) defined in the main SymPy namespace but the conventions for doing this are inconsistent:

1. evalf is a method and not a function. Worse the evalf module is importable from sympy which regularly confuses users:
```python
>>> from sympy import evalf, sqrt
>>> evalf(sqrt(2))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: 'module' object is not callable
```

2. Some functions just call the associated method (`expand` calls `.expand`) while in most other cases the method calls the function (`.factor` calls `factor`).

3. Some functions have associated `_eval_` methods (e.g. `simplify` calls `_eval_simplify`) but most do not.

## 3. Circular imports

There are a large number of methods on `Expr` that import things from the rest of `SymPy` (e.g. `factor` from polys, `collect` from simplify, `limit` from series etc.). These create circular imports since all of those other modules need to import the core. Ideally I think we just wouldn't have these methods but it's too late to git rid of them. However:

1. We should not add any more of these methods to `Expr`. There is no reason why these can't just be functions.
2. We should not use these methods anywhere in the main importable SymPy codebase because calling the method triggers a delayed import which creates potential import problems. This means that we should always use `factor()` and not `.factor()`.

## 4. non-Expr classes with Expr args

There should be some mechanism for telling functions like `trigsimp`, `factor` etc which of an object's args the function could apply to. It shouldn't be necessary for all of these functions to special case lots of different types. So maybe something like:
```
def trigsimp(obj):
    if not isinstance(obj, Expr):
        if not getattr(obj, 'has_expr_args', False):
            raise TypeError
        func, args = obj.get_expr_args
        args = [trigsimp(a) for a in args]
        return func(*args)
    # Main body of trigsimp for Expr here
```
