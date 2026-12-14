# 28477: The number of operations of a linear system solve with Cholesky decomposition should have fewer operations than LU decomposition

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28477](https://github.com/sympy/sympy/issues/28477) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2025-10-17 |
| **Updated** | 2026-01-29 |

## Body

Cholesky decomposition can be used to solve a linear system if the coefficient matrix is positive definite and this reduces the FLOPS to $1/3n^3$ (where $n$ is the size of the matrix) from $2/3n^3$  FLOPS in the LU decomposition method. I would expect to see this same improvement when counting the resulting operations in our symbolic linear solvers, but that isn't the case. It may be true that something in the symbolic algorithm prevents this improvement in general, but I'm not yet familiar with the approach taken in SymPy's code.

Here is a demonstration script:

```python
import timeit
import numpy as np
import sympy as sm
import scipy as sp
import sympy.physics.mechanics as me
import sympy.physics.mechanics.models as models

SIZE_OF_A = 4

# symbolics
kane = models.n_link_pendulum_on_cart(n=SIZE_OF_A, cart_force=False)
A, b = kane.mass_matrix, kane.forcing
T = 1/2*kane.u.T @ A @ kane.u

# extract all variables
all_syms = (A.free_symbols | b.free_symbols | set(kane.q) | set(kane.u))
all_syms.remove(me.dynamicsymbols._t)
all_syms = list(all_syms)

# random real valued floats for the variables
vals = np.random.uniform(-1, 1, len(all_syms))

# mass can't be negative
repl = {s: np.abs(v) if s.name.startswith('m') or s.name.startswith('l') else v
        for s, v in zip(all_syms, vals)}

A_numerical = A.xreplace(repl).evalf()
A_numpy = np.array(A_numerical.tolist(), dtype=float)
b_numpy = np.array(b.xreplace(repl).evalf().tolist(), dtype=float)

print('Kinetic energy is : ', T.subs(repl))
print('A is symmetric: ', A.is_symmetric())
print('A is Hermitian: ', A_numerical.is_hermitian)
print('A is positive definite: ', A_numerical.is_positive_definite)
print('A is positive semidefinite: ', A_numerical.is_positive_semidefinite)

# will raise if not positive definite
np.linalg.cholesky(A_numpy)

print('Symbolic linear solve results:')
x_lu = sm.Matrix.solve(A, b, method='LU')
print(f'LU result has {sm.count_ops(x_lu)} operations.')
eval_x_lu = sm.lambdify(all_syms, x_lu, cse=True)
print('Time to evaluate x_lu: ',
      timeit.timeit(lambda: eval_x_lu(*vals), number=1000))

x_ch = sm.Matrix.solve(A, b, method='CH')
print(f'CH result has {sm.count_ops(x_ch)} operations.')
eval_x_ch = sm.lambdify(all_syms, x_ch, cse=True)
print('Time to evaluate x_ch: ',
      timeit.timeit(lambda: eval_x_ch(*vals), number=1000))

x_cr = sm.Matrix.solve(A, b, method='CRAMER')
print(f'CRAMER result has {sm.count_ops(x_cr)} operations.')
eval_x_cr = sm.lambdify(all_syms, x_cr, cse=True)
print('Time to evaluate x_cr: ',
      timeit.timeit(lambda: eval_x_cr(*vals), number=1000))

print('Numerical solve times for scipy.linalg.solve():')
print('Time solve(A, b): ',
      timeit.timeit(lambda: sp.linalg.solve(A_numpy, b_numpy), number=1000))
print('Time solve(A, b, assum_a="pos"): ',
      timeit.timeit(lambda: sp.linalg.solve(A_numpy, b_numpy, assume_a='pos'),
                    number=1000))
```

Which produced this output for n=4:

```
In [1]: run cholesky_speed.py
Kinetic energy is :  Matrix([[0.703406085903885]])
A is symmetric:  True
A is Hermitian:  True
A is positive definite:  True
A is positive semidefinite:  True
Symbolic linear solve results:
LU result has 128109 operations.
Time to evaluate x_lu:  0.02210356499927002
CH result has 139159 operations.
Time to evaluate x_ch:  0.02467973599959805
CRAMER result has 78416 operations.
Time to evaluate x_cr:  0.033290628000031575
Numerical solve times for scipy.linalg.solve():
Time solve(A, b):  0.04240713600120216
Time solve(A, b, assum_a="pos"):  0.02343538200148032
```

The number of operations in the Cholesky result is slightly larger than the number in the LU decomposition result. This seems to be consistent for all n that I've checked. This results in similar numerical evaluation times (using lambdify with cse).

Notice the last two lines showing that the numerical linear solvers do exhibit the 2X speed up.

If the symbolic solver can result in fewer operations, this is a feature request for that result.

The symbolic Cholesky formulation will result in divide-by-zero for this matrix sometimes, whereas the other two don't seem to be affected by that.
