# 28065: Solve reaction loads and apply distributed forces Column Module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28065](https://github.com/sympy/sympy/issues/28065) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-05-14 |
| **Updated** | 2025-05-14 |

## Body

A base for the Column module has been created in pull request #28049. This pull request fixed issue #28053. This issue will focus on improving the Column module.

The load equation can now be set up for a column with multiple supports. The next step is to solve for the reaction loads and integration constants. When these unknown are calculated, the formulas for the axial forces and deformation can be derived. Take the following example:

![Image](https://github.com/user-attachments/assets/ac095aa2-6a7f-4396-8207-14fa8649ae9c)

The module can calculate the load equation, namely:

$$ q_x(x) = R_0 * SingularityFunction(x, 0, -1) - F * SingularityFunction(x, L/2, -1) + R_L * SingularityFunction(x, L, -1) $$

There are two unknown reaction loads and two unknown integration constants. These integration constants are due to the static equation:

$$
EA \frac{d^2 u}{dx^2} + q_x = 0
$$

To find the deformation equation you have to integrate twice, giving two constants. 

There are also 4 boundary conditions for this example. Every column has the following two boundary conditions for axial force at the ends:

$$
N(0^-) = 0 \quad \text{and} \quad N(L^+) = 0
$$

where:
- \( N(x) \) is the axial force in the column
- \( 0^- \) indicates a point just to the left of the column's left end
- \( L^+ \) indicates a point just to the right of the column's right end

With every support there is also an extra boundary condition for the displacement: $u(x) = 0$, where x is the location of the support.

The column module thus needs methods to integrate the load equations and solve for all unknowns. It is also smart to first add support for distributed loads. More future additions are described in issue #28053.

@tom-van-woudenberg
