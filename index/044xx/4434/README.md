# 4434: WildFunction() broken

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4434](https://github.com/sympy/sympy/issues/4434) |
| **State** | open |
| **Labels** | `Bug`, `Matching`, `imported` |
| **Opened** | 2009-03-21 |
| **Updated** | 2021-11-19 |

## Body

bc.. From our tutorial:

> > > from sympy import *
> > > x = Symbol('x')
> > > p = Wild('p')
> > > f = WildFunction('f', nofargs=1)
> > > (5_cos(x)).match(p_f)
> > > {f_: cos(x), p_: 5}
> > > (5_cos(x)).match(f) # this should also work
> > > Traceback (most recent call last):
> > >   File "<stdin>", line 1, in <module>
> > >   File "/home/one/src/sympy/git/sympy/core/basic.py", line 1298, in match
> > >     return pattern.matches(self, {})
> > >   File "sympy/core/function.py", line 409, in matches
> > >     if pattern.nargs != expr.nargs:
> > > AttributeError: 'Mul' object has no attribute 'nargs'
> > > (cos(3_x)).match(f(p*x))
> > > Traceback (most recent call last):
> > >   File "<stdin>", line 1, in <module>
> > >   File "/home/one/src/sympy/git/sympy/core/basic.py", line 1946, in **call**
> > >     raise TypeError("argument must be a dictionary")
> > > TypeError: argument must be a dictionary

p. Original issue for "#4434":https://github.com/sympy/sympy/issues/4434: "http://code.google.com/p/sympy/issues/detail?id=1335":http://code.google.com/p/sympy/issues/detail?id=1335

p. Original author: "https://code.google.com/u/Vinzent.Steinberg@gmail.com/":https://code.google.com/u/Vinzent.Steinberg@gmail.com/

p. Original owner: "https://code.google.com/u/Vinzent.Steinberg@gmail.com/":https://code.google.com/u/Vinzent.Steinberg@gmail.com/

