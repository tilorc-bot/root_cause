# 30215: LagrangesMethod stores the negative of the Jacobian of the constraints

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30215](https://github.com/sympy/sympy/issues/30215) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2026-08-05 |
| **Updated** | 2026-11-24 |

## Body

Lagrange's equations for a multibody systems takes this form (following current notation in https://docs.sympy.org/dev/explanation/modules/physics/mechanics/lagrange.html):

$$
\begin{bmatrix}
\mathbf{m}_d & \mathbf{\Lambda} \\
\mathbf{\Lambda}^T & \mathbf{0}
\end{bmatrix}
\begin{bmatrix}
\ddot{\mathbf{q}} \\
\mathbf{\lambda}
\end{bmatrix} =
\begin{bmatrix}
-\mathbf{f}_d \\
-\mathbf{f}_a
\end{bmatrix}
$$

$\mathbf{\Lambda}^T$ is the "Jacobian of the constraints".

The `LagrangesMethod` class oddly does not return this exact form. Here are the attributes of `LagrangesMethod` and what they return in term of the above equation:

- `.lam_vec`: $\mathbf{\lambda}$
- `.lam_coeffs`: $-\mathbf{\Lambda}^T$
- `.constraints_jacobian`: $\mathbf{\Lambda}^T$
- `._term3`: $-\mathbf{\Lambda}\mathbf{\lambda}$
- `._m_cd`: $\mathbf{\Lambda}^T$
- `.mass_matrix`: $\left[\mathbf{m}_d \quad -\mathbf{\Lambda}\right]$
- `.mass_matrix_full`:

$$
\begin{bmatrix}
\mathbf{I} & \mathbf{0} & \mathbf{0} \\
\mathbf{0} & \mathbf{m}_d & -\mathbf{\Lambda} \\
\mathbf{0} & \mathbf{\Lambda}^T & \mathbf{0}
\end{bmatrix}
$$

So, it is odd that the negation of $\mathbf{\Lambda}$ is returned in these attributes. The only consequence of this is that the sign of the Lagrange multipliers changes and is not consistent with the constraint definition. This isn't wrong, per se, but confusing. I'm not sure how to fix it without a backwards incompatible change to `.mass_matrix` and `.mass_matrix_full`. We'd like to keep those two attributes as universl attributes for all `*Methods` classes.

The second odd thing is that `.mass_matrix` returns the coefficients of the $\ddot{q}$ and $\lambda$. This is inconsistent with the prior `KanesMethod` which strictly returns $\mathbf{m}_d$. As mentioned in the prior paragraph, ideally the `.mass_matrix`, `.mass_matrix_full` and `.forcing`, and `.forcing_full` all return the same thing on all `*Methods` classes. But this would likely also require a backwards incompatible change.

The only solution may be to make new attributes on the `MethodBase` class for the mass matrix and forcing vector.

