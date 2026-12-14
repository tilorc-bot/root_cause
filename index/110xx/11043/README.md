# 11043: "atomic" symbols of geometry entities for lambdify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11043](https://github.com/sympy/sympy/issues/11043) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2016-04-21 |
| **Updated** | 2019-03-17 |

## Body

Hi,

Please consider the following scrip:

```
>>> x, y, xc, yc, rc = sym.symbols('x y xc yc rc')
>>> c = sym.Circle(sym.Point(xc, yc), rc)
>>> f = sym.lambdify((x,y), c.equation(), "numpy") 
>>> print f(0,0)
>>> print sym.Derivative(f(x,y), x, evaluate=True)
```

The result of running the script in Ubuntu is sound:

```
-rc**2 + xc**2 + yc**2
2*x - 2*xc
```

Unfortunately the result in Mac is otherwise:

```
-rc**2 + (x - xc)**2 + (y - yc)**2
0
```

It seems that in Mac `sym.lambdify` fails to associate the existing symbolic `x, y` in the expression `c.equation()` with those `x,y` that are passed to the `sym.lambdify`. As a consequence `f` does not become a function of `x,y`.

PS: 
Ubuntu: 14.04, Python 2.7 - sympy 0.7.4.1

Mac OS: El Capitan, Python 2.7 - sympy 0.7.4.1 and 1.0
I have tried the sympy library through anaconda, pycharm (for sympy 0.7.4.1) and compiling from source (for sympy 1.0). I have also tried on other Mac machines.

