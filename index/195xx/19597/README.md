# 19597: Feature request: use symbols like functions in Integral, Derivative, dsolve etc.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19597](https://github.com/sympy/sympy/issues/19597) |
| **State** | open |
| **Labels** | `assumptions`, `core`, `solvers.dsolve` |
| **Opened** | 2020-06-19 |
| **Updated** | 2020-06-25 |

## Body

I would like to use `dsolve` on symbolic expressions such as e.g.:
```
a = Symbol('a')
x = Symbol('x', positive=True)
y = Symbol('y', positive=True)
z = Symbol('z')
dsolve(Derivative(y(x),x)/z(x))
```
However, this returns an error: `TypeError: 'Symbol' object is not callable`
For this to work, I have to define `y` and `z` as functions, but then I cannot pass any assumptions to them, e.g.:
```
a = Symbol('a')
x = Symbol('x', positive=True)
y = Function('y')
z = Function('z')
dsolve(Derivative(y(x),x)/z(x) - a)
```
Would it be possible to extend `Symbol` so that the first example would work?
