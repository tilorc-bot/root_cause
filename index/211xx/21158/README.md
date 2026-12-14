# 21158: matrix product with a noncommutative symbol not honored

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21158](https://github.com/sympy/sympy/issues/21158) |
| **State** | open |
| **Labels** | `NonCommutative`, `matrices` |
| **Opened** | 2021-03-24 |
| **Updated** | 2021-03-29 |

## Body

A short example showing the (I think is an) error, or misbehavior


```
import sympy as sp

dPhi_dd_inv = sp.Symbol("dPhi_dd_inv", commutative=False)
dPhi_dz = sp.Symbol("dPhi_dz", commutative=False)

R=sp.Matrix([[-dPhi_dd_inv*dPhi_dz], [1]])

z_m_z0 = sp.Symbol("z_m_z0", commutative=False)

q_m_q0=R*z_m_z0

q_m_q0

Out[6]: 
Matrix([
[-z_m_z0*dPhi_dd_inv*dPhi_dz],
[                     z_m_z0]])

# Should be

R*(sp.eye(1)*z_m_z0)

Out[8]: 
Matrix([
[-dPhi_dd_inv*dPhi_dz*z_m_z0],
[                     z_m_z0]])

```
For the curious, I'm using symbols to represent abstract matrices.

Best regards,

Javier
