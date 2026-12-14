# 28167: Springed supports and hinges in Column module, update boundary conditions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28167](https://github.com/sympy/sympy/issues/28167) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-06-19 |
| **Updated** | 2025-06-19 |

## Body

Springed hinges and supports are structural elements that give resistance to their displacement. Currently only pinned supports (that are fixed), and telescope hinges (that are free to move) have been implemented. Springed telescope hinges can be modeled as follows:

![Image](https://github.com/user-attachments/assets/c6a9b401-bfc7-4f91-8e98-3455a6730f6d)

The boundary conditions for this type of hinge is as follows:

$$
F(a) = K_u * u_v
$$

where F(a) is the axial force of the structure applied to the hinge, $K_u$ is the spring stiffness and $u_v$ the displacement of the spring. The remaining axial force on each side of this spring is thus 'absorbed' by the spring, and does not transfer to the other element. 

Normal pinned supports have a boundary conditions where $u(a) = 0$. Springed supports can be modeled as follows:

![Image](https://github.com/user-attachments/assets/c7c7cf5f-0495-45e3-9eeb-3bdb74a8d4fa)

The boundary condition is now:

$$
u(a) = -F_{veer} / K_u
$$

where u(a) is the displacement at the support and $F_{veer}$ is the reaction force of the support.

The column module currently only saves the locations of the boundary conditions for forces and displacements. This is because up until now all values of these conditions have been zero. With springed supports and hinges, this is not the case. The manner in which boundary conditions are saved thus also has to change, their value also has to be stored.

@tom-van-woudenberg
