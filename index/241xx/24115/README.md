# 24115: solve of quadratic congruence leads to infinite recursion depth

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24115](https://github.com/sympy/sympy/issues/24115) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2022-10-05 |
| **Updated** | 2022-10-05 |

## Body

```
solve(Mod(x**2, 4096), x)
```

leads to infinite recursion depth:

```
>>> solve(Mod(x**2, 4096), x)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1142, in solve
    solution = _solve(f[0], *symbols, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1758, in _solve
    iv = _solve(u - t, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1809, in _solve
    soln = _tsolve(f_num, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 2782, in _tsolve
    return _solve(rewrite - rhs, sym, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1758, in _solve
    iv = _solve(u - t, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1809, in _solve
    soln = _tsolve(f_num, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 2782, in _tsolve
    return _solve(rewrite - rhs, sym, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1758, in _solve
    iv = _solve(u - t, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1809, in _solve
    soln = _tsolve(f_num, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 2782, in _tsolve
    return _solve(rewrite - rhs, sym, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1758, in _solve
    iv = _solve(u - t, symbol, **flags)
...
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1809, in _solve
    soln = _tsolve(f_num, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 2782, in _tsolve
    return _solve(rewrite - rhs, sym, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1758, in _solve
    iv = _solve(u - t, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1809, in _solve
    soln = _tsolve(f_num, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 2782, in _tsolve
    return _solve(rewrite - rhs, sym, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1758, in _solve
    iv = _solve(u - t, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1809, in _solve
    soln = _tsolve(f_num, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 2782, in _tsolve
    return _solve(rewrite - rhs, sym, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1758, in _solve
    iv = _solve(u - t, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1809, in _solve
    soln = _tsolve(f_num, symbol, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 2782, in _tsolve
    return _solve(rewrite - rhs, sym, **flags)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 1546, in _solve
    f_num, sol = solve_linear(f, symbols=symbols)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/solvers/solvers.py", line 2254, in solve_linear
    dnewn_dxi = newn.diff(xi)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/expr.py", line 3567, in diff
    return _derivative_dispatch(self, *symbols, **assumptions)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py", line 1914, in _derivative_dispatch
    return Derivative(expr, *variables, **kwargs)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py", line 1442, in __new__
    obj = cls._dispatch_eval_derivative_n_times(expr, v, count)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py", line 1903, in _dispatch_eval_derivative_n_times
    return expr._eval_derivative_n_times(v, count)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/basic.py", line 1785, in _eval_derivative_n_times
    obj2 = obj._eval_derivative(s)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/cache.py", line 70, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/add.py", line 508, in _eval_derivative
    return self.func(*[a.diff(s) for a in self.args])
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/add.py", line 508, in <listcomp>
    return self.func(*[a.diff(s) for a in self.args])
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/expr.py", line 3567, in diff
    return _derivative_dispatch(self, *symbols, **assumptions)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py", line 1914, in _derivative_dispatch
    return Derivative(expr, *variables, **kwargs)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py", line 1442, in __new__
    obj = cls._dispatch_eval_derivative_n_times(expr, v, count)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py", line 1903, in _dispatch_eval_derivative_n_times
    return expr._eval_derivative_n_times(v, count)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/basic.py", line 1785, in _eval_derivative_n_times
    obj2 = obj._eval_derivative(s)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py", line 610, in _eval_derivative
    l.append(df * da)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/decorators.py", line 236, in _func
    return func(self, other)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/decorators.py", line 106, in binary_op_wrapper
    return func(self, other)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/expr.py", line 218, in __mul__
    return Mul(self, other)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/cache.py", line 70, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py", line 2339, in __hash__
    return super().__hash__()
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/basic.py", line 158, in __hash__
    h = hash((type(self).__name__,) + self._hashable_content())
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py", line 2343, in _hashable_content
    ) + tuple(ordered([(v, p) for v, p in
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/function.py", line 2344, in <listcomp>
    zip(self.variables, self.point) if not self.expr.has(v)]))
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/cache.py", line 70, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/basic.py", line 382, in __eq__
    if a != b:
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/containers.py", line 100, in __eq__
    return super().__eq__(other)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/basic.py", line 382, in __eq__
    if a != b:
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/basic.py", line 381, in __eq__
    a, b = self._hashable_content(), other._hashable_content()
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/symbol.py", line 453, in _hashable_content
    return Symbol._hashable_content(self) + (self.dummy_index,)
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/symbol.py", line 342, in _hashable_content
    return (self.name,) + tuple(sorted(self.assumptions0.items()))
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/core/symbol.py", line 355, in assumptions0
    in self._assumptions.items() if value is not None}
RecursionError: maximum recursion depth exceeded while calling a Python object
```

`quadratic_congruence` can find the solution basis immediately.

```
>>> quadratic_congruence(1, 0, 0, 4096)
[0, 64, 128, 192, 256, 320, 384, 448, 512, 576, 640, 704, 768, 832, 896, 960, 1024, 1088, 1152, 1216, 1280, 1344, 1408, 1472, 1536, 1600, 1664, 1728, 1792, 1856, 1920, 1984, 2048, 2112, 2176, 2240, 2304, 2368, 2432, 2496, 2560, 2624, 2688, 2752, 2816, 2880, 2944, 3008, 3072, 3136, 3200, 3264, 3328, 3392, 3456, 3520, 3584, 3648, 3712, 3776, 3840, 3904, 3968, 4032]
```
