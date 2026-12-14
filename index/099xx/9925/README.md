# 9925: evaluate=False after substitution/replacement

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9925](https://github.com/sympy/sympy/issues/9925) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2015-09-18 |
| **Updated** | 2019-03-20 |

## Body

Some people may wish to use SymPy to represent formulae in non-canonical form.

Ordinary construction of _Mul_, _Add_, and _Pow_ may take the optional parameter _evaluate=False_ to do so.

It would be useful to add this possibility to _.subs( ... )_, _.replace( ... )_, and _.xreplace( ... )_.

That is, adding support for such an expression:

```
>>> expression = x/y
>>> expression.xreplace({x: x/h, y: y/h})
x/y
>>> expression.xreplace({x: x/h, y: y/h}, evaluate=False)
(x/h)/(y/h)
```

Currently, it's possible by object construction:

```
In [1]: ;var x,y,h
Out[1]: (x, y, h)

In [2]: expr = x/y

In [3]: expr.xreplace({x:x/h, y:y/h})
Out[3]: 
x
-
y

In [4]: Mul(x/h, Pow(y/h, -1), evaluate=False)
Out[4]: 
x h
-*-
h y

In [5]: Mul(x/h, Pow(y/h, -1, evaluate=False), evaluate=False)
Out[5]: 
/x\
|-|
\h/

---
/y\
|-| 
\h/ 
```

A possible application example:
http://stackoverflow.com/questions/32612706/collecting-a-fraction-expression-within-a-larger-fraction-sympy

