# 22106: Lambdify Fails for 3+ Piecewise in Single Expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22106](https://github.com/sympy/sympy/issues/22106) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2021-09-17 |
| **Updated** | 2023-08-09 |

## Body

I'm running into an edge-case with `lambdify` when multiple Piecewise are being summed together. This may be related to #19441.

- What can I do to fix this problem?
- In absence of a true fix, my actual use case is counting the number of non-zero values for a given list of symbols (which in essence of what my `count_zeros` in my generator function tries to achieve). The Piecewise achieves this in principle, but if there is a more elegant solution please let me know!

Below is some reproducible code.

```
from sympy import Eq, GreaterThan, Matrix, Piecewise, Symbol, lambdify


def generate(num):
    count_zeros = 0
    symbols = []
    for i in range(num):
        s = chr(97 + i)
        symbol = Symbol(s, real=True)

        count_zeros += Piecewise((1, Eq(symbol, 0)), (0, True))
        symbols.append(symbol)

    return symbols, count_zeros


def get_matrix(count_zeros):
    eq_two = Piecewise((1, Eq(count_zeros, 2)), (0, True))
    ge_one = Piecewise((1, GreaterThan(count_zeros, 1)), (0, True))
    ge_two = Piecewise((1, GreaterThan(count_zeros, 2)), (0, True))

    eqns = Matrix([eq_two, ge_one, ge_two])

    return eqns


def call_lambdify(symbols, count_zeros):
    eqns = get_matrix(count_zeros)
    func = lambdify(symbols, eqns)

    inputs = [[0, 1]] * len(symbols)
    out = func(*inputs)

    return out


call_lambdify(*generate(1))  # ok
call_lambdify(*generate(2))  # ok
call_lambdify(*generate(3))  # errors
```

Traceback:
```
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
<timed exec> in <module>

<timed exec> in call_lambdify(symbols, count_zeros)

<lambdifygenerated-15> in _lambdifygenerated(a, b, c)
      1 def _lambdifygenerated(a, b, c):
----> 2     return (array([[select([select([logical_and.reduce((equal(a, 0),equal(b, 0),equal(c, 0))),True], [False,select([logical_and.reduce((equal(a, 0),logical_or.reduce((equal(a, 0),equal(b, 0))),logical_or.reduce((equal(a, 0),equal(c, 0))),logical_or.reduce((equal(b, 0),equal(c, 0))))),True], [True,select([equal(a, 0),True], [False,logical_and.reduce((equal(b, 0),equal(c, 0)))], default=nan)], default=nan)], default=nan),True], [1,0], default=nan)], [select([logical_or.reduce((equal(a, 0),equal(b, 0),equal(c, 0))),True], [1,0], default=nan)], [select([select([logical_and.reduce((equal(a, 0),logical_or.reduce((equal(a, 0),equal(b, 0))),logical_or.reduce((equal(a, 0),equal(c, 0))),logical_or.reduce((equal(b, 0),equal(c, 0))),logical_or.reduce((equal(a, 0),equal(b, 0),equal(c, 0))))),True], [True,select([equal(a, 0),True], [False,logical_and.reduce((equal(b, 0),equal(c, 0)))], default=nan)], default=nan),True], [1,0], default=nan)]]))

<__array_function__ internals> in select(*args, **kwargs)

~/mambaforge/envs/dev/lib/python3.8/site-packages/numpy/lib/function_base.py in select(condlist, choicelist, default)
    687     for i, cond in enumerate(condlist):
    688         if cond.dtype.type is not np.bool_:
--> 689             raise TypeError(
    690                 'invalid entry {} in condlist: should be boolean ndarray'.format(i))
    691 

TypeError: invalid entry 0 in condlist: should be boolean ndarray
```
