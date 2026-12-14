# 8204: NotImplementedError: can't reduce [pi*Abs(x)**pi*sign(x)/Abs(x) >= 0]

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8204](https://github.com/sympy/sympy/issues/8204) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2014-10-06 |
| **Updated** | 2019-03-24 |

## Body

This works:

``` python
f = Lambda(x, abs(x)**2)

solve(f(x).diff() >= 0)
## And(0 <= x, x < oo)
```

but this does not work:

``` python
f = Lambda(x, abs(x)**pi)

solve(f(x).diff() >= 0)
Traceback (most recent call last):

  File "<ipython-input-61-04977f1a4508>", line 1, in <module>
    solve(f(x).diff() >= 0)

  File "sympy/solvers/solvers.py", line 695, in solve
    return reduce_inequalities(f, symbols=symbols)

  File "sympy/solvers/inequalities.py", line 508, in reduce_inequalities
    raise NotImplementedError("can't reduce %s" % inequalities)

NotImplementedError: can't reduce [pi*Abs(x)**pi*sign(x)/Abs(x) >= 0]
```

