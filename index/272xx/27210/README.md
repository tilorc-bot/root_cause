# 27210: metric_to_Christoffel_1st giving zeros

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27210](https://github.com/sympy/sympy/issues/27210) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-10-30 |
| **Updated** | 2024-10-30 |

## Body

Hello,

Maybe it is not a bug and I am using it incorrectly, but the following code:

```
import sympy as sp;
import sympy.diffgeom as spdg

tau = sp.symbols('tau', real=True)
rho, theta, phi = sp.symbols('rho theta phi', real=True)
r = (3/2*(rho-tau))**(2/3)

m = spdg.Manifold('M', 4)
p = spdg.Patch('P', m)
Lemaitre = spdg.CoordSystem('Lemaitre', p, (tau, rho, theta, phi))

dtau, drho, dtheta, dphi = Lemaitre.base_oneforms()

metric = -spdg.TensorProduct(dtau, dtau) + 1/r*spdg.TensorProduct(drho, drho) + r**2*spdg.TensorProduct(dtheta, dtheta) + r**2*sp.sin(theta)**2*spdg.TensorProduct(dphi, dphi)

christoffel_1 = spdg.metric_to_Christoffel_1st(metric)
# christoffel_1 = spdg.metric_to_Christoffel_1st(metric, (tau, rho, theta, phi))
print(christoffel_1);
```

Gives a tensor full of zeros. However, if I do the following change in Sympy:

https://github.com/sympy/sympy/blob/9f8a5d50c675a9a677f873180b1b067cff7ce4ba/sympy/diffgeom/diffgeom.py#L2092

`deriv_matrices = [matrix.applyfunc(d) for d in coord_sys.base_vectors()]` -> `deriv_matrices = [diff(matrix, sym) for sym in syms]`

Passing `syms` as a second argument of `def metric_to_Christoffel_1st(expr, syms):`, and using call:

`christoffel_1 = spdg.metric_to_Christoffel_1st(metric, (tau, rho, theta, phi))`.

I get a result which seems correct.

As I do not really understand the problematic line `deriv_matrices =` I have some difficulties to identify clearly the problem, but it looks that in a way or another the symbols `(tau, rho, theta, phi)` are not properly tracked when passed to the function.

Regards,
