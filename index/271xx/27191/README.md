# 27191: nonlinsolve raises AttributeError: 'Complexes' object has no attribute '_eval_conjugate'

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27191](https://github.com/sympy/sympy/issues/27191) |
| **State** | open |
| **Labels** | `solvers`, `solvers.nonlinsolve`, `solvers.solve` |
| **Opened** | 2024-10-25 |
| **Updated** | 2024-10-27 |

## Body

This _may_ be the same problem as #26798, but I figured I should report it just in case.  Given matrices _X_ and _B_ (not necessarily square), I'd like to find a unitary matrix _U_ such that _UX=B_.  Here's my code:
```Python
U = Matrix([[symbols(f'u_{r}_{c}') for c in range(1, 5)] for r in range(1, 5)])
X = Matrix(4, 4, [1,1,-1,-1, 1,-1,1,-1, -1,-1,1,1, -1,1,-1,1])/2
B = Matrix(4, 4, [1,0,0,-1, 0,1,-1,0, 0,0,0,0, 0,0,0,0])
soln = nonlinsolve(list(U @ X - B) + list(U @ U.H - eye(4)), list(U))
```
(This is my very first SymPy program so feel free to correct/improve anything.)

When I run the above, I get the error,
```
  File "/tmp/newer-sympy/.venv/lib/python3.12/site-packages/sympy/functions/elementary/complexes.py", line 868, in eval
    obj = arg._eval_conjugate()
          ^^^^^^^^^^^^^^^^^^^
AttributeError: 'Complexes' object has no attribute '_eval_conjugate'
```

The problem goes away if I declare my variables as reals (which offer a solution for this test case):
```Python
U = Matrix([[symbols(f'u_{r}_{c}', real=True) for c in range(1, 5)] for r in range(1, 5)])
```

This is with SymPy eda48cf0c17afc05e67dcf641d8d216892d8e466, but I recall seeing the problem with v1.13.3 as well.
