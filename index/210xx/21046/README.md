# 21046: Issue with the domain of a function obtained with diff() method

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21046](https://github.com/sympy/sympy/issues/21046) |
| **State** | open |
| **Labels** | `assumptions`, `core` |
| **Opened** | 2021-03-06 |
| **Updated** | 2021-03-11 |

## Body

I've problems with the following code.

> from sympy import *
from IPython.display import Math
t = Symbol('t', real=True)
display(Math(latex("t is complex? " + str(t.is_complex))))
display(Math(latex("t is real? " + str(t.is_real))))
display(Math(latex("t is imaginary? " + str(t.is_imaginary))))
print()
f = Function('f', real = True)(t)
display(Math(latex("f is complex? " + str(f.is_complex))))
display(Math(latex("f is real? " + str(f.is_real))))
display(Math(latex("f is imaginary? " + str(f.is_imaginary))))
print()
g = f.diff(t)
display(Math("g(t)=" + latex(g)))
print()
display(Math(latex("g is complex? " + str(g.is_complex))))
display(Math(latex("g is real? " + str(g.is_real))))
display(Math(latex("g is imaginary? " + str(g.is_imaginary))))
print()
display(Math("Re\{g(t)\}=" + latex(re(g))))
display(Math("Im\{g(t)\}=" + latex(im(g))))

In output you can see that the function g(t) is the first derivative of the function f(t), but the code

> g.is_complex

returns None.
As before also 

> g.is_real
g.is_imaginary

return None.
The question is, defining t and f(t) as real, shouldn't g(t) be real?

> im(g)

shouldn't be 0?
However, shouldn't g(t) be complex anyway?

if it can be useful, i am using Python 3.7.1 and Sympy 1.7.1
