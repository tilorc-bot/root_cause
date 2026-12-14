# 6406: pretty print of a derivative with a substituted argument

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6406](https://github.com/sympy/sympy/issues/6406) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `printing` |
| **Opened** | 2012-06-27 |
| **Updated** | 2021-11-19 |

## Body

```
Hi,

Defining 
f = symbols('f', cls=Function)
t, x = symbols('t x')

I noticed a issue with the pretty print of f'(x-t).

Indeed :
f(t).diff(t)
-> nicely pretty prints as "∂f(t)/∂t"

but :
f(t).diff(t).subs(t, x-t)
-> pretty prints is just a pretty raw display of the underlying Subs instance :
Subs(Derivative(f(_t), _t), (_t,), (-t + x,))
while displaying f'(x-t) may be more readable.

Best,
Pierre
```

Original issue for #6406: http://code.google.com/p/sympy/issues/detail?id=3307
Original author: https://code.google.com/u/106969333070346612002/

