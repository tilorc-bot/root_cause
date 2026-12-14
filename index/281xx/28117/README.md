# 28117: Telescope hinges in Column module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28117](https://github.com/sympy/sympy/issues/28117) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-06-05 |
| **Updated** | 2025-06-05 |

## Body

In this issue, the problem surrounding telescope hinges will be described. Telescope hinges are hinges where the column is free to move in the axial direction. This leads to a new unknown, u_s, the column is free to move at the location of the hinge. This new unknown also comes with a new boundary condition, the axial force at location s has to be zero. A schematization of a telescope hinge applied to a 1D column object is shown below:

![Image](https://github.com/user-attachments/assets/6f30b7a7-344e-40e9-b486-eccd3a29a23c)

The influence of a telescope hinge can be applied to the load equation through a singularity function of order -2:

$$
u_s * &lang; x - S &rang; ^{-2}
$$

@tom-van-woudenberg
