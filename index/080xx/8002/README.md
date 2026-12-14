# 8002: simplify()ing or cancel()ing expressions involving scalar fields completely broken

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8002](https://github.com/sympy/sympy/issues/8002) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2014-09-09 |
| **Updated** | 2019-03-24 |

## Body

I ran the following code on SymPy Live ([link to the session](http://bit.ly/1BpiWKg)).

``` python
>>> from sympy.diffgeom.rn import R2
>>> A = Function('A')(R2.x, R2.y)
>>> A
A(x,y)
>>> simplify(A**2 * x * A**-2)
x
>>> cancel(A**2 * x * A**-2)
x
>>> X = Function('X')(R2.x, R2.y)
>>> simplify(A**2 * X * A**-2)
Traceback (most recent call last): File "<string>", line 1, in <module> File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/simplify/simplify.py", line 3718, in simplify short = shorter(powsimp(expr, combine='exp', deep=True), powsimp(expr), expr) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/simplify/simplify.py", line 3677, in shorter return min(choices, key=measure) File "/base/data/home/apps/s~sympy-live-hrd/43.373169527249054993/sympy/sympy/core/function.py", line 2139, in count_ops if a.is_Rational: AttributeError: 'int' object has no attribute 'is_Rational'
>>> cancel(A**2 * X * A**-2)
A^2(x,y)X(x,y)A^−2(x,y)
```

Regarding the last expression, I guess cancel() is supposed to behave like in the first case above. The fact that it does not and thus the most basic simplifications (like canceling) are not performed on (usually complicated) things like the Christoffel symbols and the Riemann tensor's components, makes sympy.diffgeom _pretty much useless_ for many cases. After all, most of the time, you don't know the exact form of the underlying metric (in terms of basic functions), hence need to use undefined functions (i.e. scalar fields) for the metric components.

The behavior is the same when I run the code on my computer with Python 3 (SymPy version 0.7.5).

**Update:**
Found another (related?) bug:

```
>>> cancel(A**2 * R2.x * A**-2)
1 # should be R2.x
```

So it seems algebra in `sympy.diffgeom` is more or less completely broken.

