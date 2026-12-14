# 5725: Piecewise should use a different syntax for "otherwise"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5725](https://github.com/sympy/sympy/issues/5725) |
| **State** | open |
| **Labels** | `Bug`, `core`, `functions.elementary.piecewise`, `imported` |
| **Opened** | 2011-08-06 |
| **Updated** | 2019-04-22 |

## Body

This is something that's been bothering me for a while.  Piecewise has the following syntax (I quote the docstring):
```
Usage
=====
  Piecewise( (expr,cond), (expr,cond), ... )
    - Each argument is a 2-tuple defining a expression and condition
    - The conds are evaluated in turn returning the first that is True.
      If any of the evaluated conds are not determined explicitly False,
      e.g. x < 1, the function is returned in symbolic form.
    - If the function is evaluated at a place where all conditions are False,
      a ValueError exception will be raised.
    - Pairs where the cond is explicitly False, will be removed.

Examples
========
  >>> from sympy import Piecewise, log
  >>> from sympy.abc import x
  >>> f = x**2
  >>> g = log(x)
  >>> p = Piecewise( (0, x<-1), (f, x<=1), (g, True))
  >>> p.subs(x,1)
  1
  >>> p.subs(x,5)
  log(5)
```
The problem is the use of (g, True) for the "otherwise" condition.  The problem is that if a conditional reduces to True, then this will be interpreted as an "otherwise" condition rather than returning it.  
```
In [7]: Piecewise((f(x), x < 0), (x, 1 > 0))
Out[7]: 
⎧f(x)  for x < 0
⎨               
⎩ x    otherwise
```
This is also inconsistent in that it treats it correctly if only one condition is given:
```
In [6]: Piecewise((x, 1 > 0))
Out[6]: x
```
But this is just because it looks like an "otherwise" condition with no other conditions.  

By the way, slightly related is issue #5666 .  

Unfortunately, this means breaking the syntax of Piecewise, but I think it should be done, as I'm quite convinced that the current way is wrong.

What's a better syntax?  Here's what Maple does:
```
piecewise(cond_1, f_1, cond_2, f_2, ..., cond_n, f_n, f_otherwise)
```
Although their conditions and functions are backwards (I like very much our (expr, cond) syntax), I think that making the last term the otherwise condition might work.

Or another option would be to make the otherwise condition a single element tuple.  This would have the advantage of potentially allowing Piecewise to return a Tuple without syntactical confusion.  

Indeed, I like this second option better.  So let's:

- Allow Piecewise((expr, cond), ..., (otherwise_expr,)) syntax
- Make Piecewise use the above syntax internally (i.e., for .args)
- Deprecate Piecewise(expr, cond), ..., (otherwise_expr, True)) syntax

This should be done before the next release, so we can start a deprecation cycle.

Original issue for #5725: http://code.google.com/p/sympy/issues/detail?id=2626
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5666

