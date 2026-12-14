# 10938: FallingFactorial(k, k-1) can be simplified

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10938](https://github.com/sympy/sympy/issues/10938) |
| **State** | open |
| **Labels** | `functions`, `simplify` |
| **Opened** | 2016-03-31 |
| **Updated** | 2019-03-19 |

## Body

Currently, if

``` python
>>> k = Symbol('k', integer=True)
```

then

``` python
>>> ff(k, k)
factorial(k)
```

but

``` python
>>> fk(k, k-1)
FallingFactorial(k, k - 1)
```

and even

``` python
>>> simplify(ff(k, k-1))
zoo/gamma(-k)
```

and

``` python
solve(Eq(ff(k, k-1), factorial(k)))
```

raises

``` pytb
Traceback (most recent call last):
  File "<ipython-input-32-0b07fff95566>", line 1, in <module>
    solve(Eq(ff(k, k-1), factorial(k)))
  File "sympy/solvers/solvers.py", line 1053, in solve
    solution = _solve(f[0], *symbols, **flags)
  File "sympy/solvers/solvers.py", line 1619, in _solve
    raise NotImplementedError('\n'.join([msg, not_impl_msg % f]))
NotImplementedError: multiple generators [FallingFactorial(k, k - 1), factorial(k)]
No algorithms are implemented to solve equation FallingFactorial(k, k - 1) - factorial(k)
```

I think `ff(k, k-1)` should be simplified to `factorial(k)`, just like `ff(k, k)`.

