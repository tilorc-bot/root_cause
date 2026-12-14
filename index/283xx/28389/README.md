# 28389: Incorrect PieceWise result of integration in Sympy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28389](https://github.com/sympy/sympy/issues/28389) |
| **State** | open |
| **Labels** | `integrals`, `integrals.risch` |
| **Opened** | 2025-09-07 |
| **Updated** | 2026-12-09 |

## Body

Result of integrating a function
```
x,z = symbols('x z', real=True); x,z
px,pz = symbols('p_x p_z'); px,pz
xxe = exp( pz*z + px*x ); xxe
xxe.integrate(z)
```
in second case of PieceWise doesn't include the multiplier ( exp(px*x) )

<img width="170" height="150" alt="Image" src="https://github.com/user-attachments/assets/1616555d-d01a-4c34-9883-823941a285cc" />

In the first case, PieceWise contains it; in the second, it does not.

https://stackoverflow.com/questions/79757679/incorrect-piecewise-result-of-integration-in-sympy?noredirect=1#comment140719387_79757679


