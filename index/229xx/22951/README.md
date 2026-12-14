# 22951: No algorithms are implemented to solve equation besseli(1, x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22951](https://github.com/sympy/sympy/issues/22951) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2022-01-29 |
| **Updated** | 2022-01-30 |

## Body

- Trying to solve for zeroes of Airy disk - intensity function : https://en.wikipedia.org/wiki/Airy_disk#Mathematical_formulation
- It should be a 1st order Bessel function
- sympy is using `besseli` instead of `besselj` ?

```
q = sympy.Symbol( "q" )
x = sympy.Symbol( "x" )
sympy.solve( sympy.Sum( ( ( ( -1**q ) / ( sympy.factorial( q ) * sympy.gamma( q + 1 + 1 ) ) ) * ( ( x / 2 )**( ( 2*q ) + 1 ) ) ) , ( q , 0 , sympy.oo ) ).doit() , x )
```
Returns :

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/local/lib/python3.9/site-packages/sympy/solvers/solvers.py", line 1095, in solve
    solution = _solve(f[0], *symbols, **flags)
  File "/usr/local/lib/python3.9/site-packages/sympy/solvers/solvers.py", line 1383, in _solve
    soln = _solve(m, symbol, **flags)
  File "/usr/local/lib/python3.9/site-packages/sympy/solvers/solvers.py", line 1714, in _solve
    raise NotImplementedError('\n'.join([msg, not_impl_msg % f]))
NotImplementedError:
No algorithms are implemented to solve equation besseli(1, x)
```

