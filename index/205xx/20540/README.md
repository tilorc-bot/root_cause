# 20540: sympy.stats API should support objects obtained by indexing JointRandomSymbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20540](https://github.com/sympy/sympy/issues/20540) |
| **State** | open |
| **Labels** | `floats`, `integrals.definite`, `stats` |
| **Opened** | 2020-12-04 |
| **Updated** | 2020-12-07 |

## Body

Since, Sympy 1.6, the following crash happens, when I try to calculate the expected value of an exponentiated multivariate normal variable.

```python
import sympy
import sympy.stats

X = sympy.stats.Normal('X', [0, 0], [[1, 0.1], [0.1, 1]])

sympy.stats.E(sympy.exp(X[0]))
```

crash with the following error

```
Traceback (most recent call last):

  File "<ipython-input-3-c601d87ef2e1>", line 5, in <module>
    sympy.stats.E(sympy.exp(X[0]))

  File "/home/.local/lib/python3.8/site-packages/sympy/stats/rv.py", line 770, in expectation
    return Expectation(expr, condition).doit(**kwargs)

  File "/home/.local/lib/python3.8/site-packages/sympy/stats/symbolic_probability.py", line 277, in doit
    return result.doit(**hints)

  File "/home/.local/lib/python3.8/site-packages/sympy/integrals/integrals.py", line 577, in doit
    ret = try_meijerg(function, xab)

  File "/home/.local/lib/python3.8/site-packages/sympy/integrals/integrals.py", line 549, in try_meijerg
    res = meijerint_definite(function, x, a, b)

  File "/home/.local/lib/python3.8/site-packages/sympy/integrals/meijerint.py", line 1795, in meijerint_definite
    res1 = _meijerint_definite_2(f.subs(x, x + c), x)

  File "/home/.local/lib/python3.8/site-packages/sympy/integrals/meijerint.py", line 1927, in _meijerint_definite_2
    res = _meijerint_definite_3(g, x)

  File "/home/.local/lib/python3.8/site-packages/sympy/integrals/meijerint.py", line 1944, in _meijerint_definite_3
    ress = [_meijerint_definite_4(g, x) for g in f.args]

  File "/home/.local/lib/python3.8/site-packages/sympy/integrals/meijerint.py", line 1944, in <listcomp>
    ress = [_meijerint_definite_4(g, x) for g in f.args]

  File "/home/.local/lib/python3.8/site-packages/sympy/integrals/meijerint.py", line 1997, in _meijerint_definite_4
    gs = _rewrite2(f, x)

  File "/home/.local/lib/python3.8/site-packages/sympy/integrals/meijerint.py", line 1583, in _rewrite2
    if any(_rewrite_single(expr, x, False) is None for expr in _mul_args(g)):

  File "/home/.local/lib/python3.8/site-packages/sympy/integrals/meijerint.py", line 1583, in <genexpr>
    if any(_rewrite_single(expr, x, False) is None for expr in _mul_args(g)):

  File "/home/.local/lib/python3.8/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)

  File "/home/.local/lib/python3.8/site-packages/sympy/integrals/meijerint.py", line 1471, in _rewrite_single
    r1 = _get_coeff_exp(unpolarify(fac.subs(subs).subs(z, x),

  File "/home/.local/lib/python3.8/site-packages/sympy/integrals/meijerint.py", line 338, in _get_coeff_exp
    raise _CoeffExpValueError('expr not of form a*x**b: %s' % expr)

_CoeffExpValueError: expr not of form a*x**b: 1.00000000000000
```

A similar example without exponentiation works:

```python
import sympy
import sympy.stats

X = sympy.stats.Normal('X', [0, 0], [[1, 0.1], [0.1, 1]])

sympy.stats.E(X[0] * X[1])
```

(returns 0.100000000000000)

Trying to calculate the variance gives the same error.
