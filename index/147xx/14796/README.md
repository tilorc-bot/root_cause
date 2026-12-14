# 14796: Substituiton of UndefinedFunction in Integral fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14796](https://github.com/sympy/sympy/issues/14796) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-06-13 |
| **Updated** | 2020-03-12 |

## Body

Consider the problem

```
import sympy as sp
x = sp.symbols("x")
f, g = sp.symbols("f g", cls=sp.Function)
expr = f(x) + f(1) + 10
```
where `expr.subs(f, g)` yields: `g(1) + g(x) + 10`. But if the same expression is the argument of an integral
```
int_expr = sp.Integral(expr, (x, 0, 1))
```
the substitution `int_expr.subs(f, g)` fails with 

> Traceback (most recent call last):
>   File "/home/cklb/workspace/sympy/sympy/core/cache.py", line 93, in wrapper
>     retval = cfunc(*args, **kwargs)
>   File "/home/cklb/workspace/sympy/sympy/core/basic.py", line 1031, in _subs
>     rv = self._eval_subs(old, new)
>   File "/home/cklb/workspace/sympy/sympy/concrete/expr_with_limits.py", line 346, in _eval_subs
>     if len(xab[0].free_symbols.intersection(old.free_symbols)) != 0:
> TypeError: 'property' object is not iterable .

Herein, `old` is the `UndefinedFunction` f and `old.free_symbols` is returning the property object.
As it occures to me, polling the property `free_symbols` should return a (possibly) empty set which is what the `_eval_subs` routine is looking for. Since I was not able to deduce where this property is handled that's all I have to offer as a starting point.

I'm aware of the fact that doing a `int_expr.subs(f(x), g(x))` won't fail but this will not substitude `f(1)`, thus yielding  `Integral(f(1) + g(x) + 10, (x, 0, 1))`. 

My current workaround is to use the rather cumbersome call
```
int_expr.replace(f, lambda _x: g(_x))
```
which correctly yields  `Integral(g(1) + g(x) + 10, (x, 0, 1))` but doesn't scale nicely if the involved functions depend on different ammounts of parameters.
