# 14705: A_matrix in Linearize method has second derivate of q ! 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14705](https://github.com/sympy/sympy/issues/14705) |
| **State** | open |
| **Labels** | `physics.mechanics` |
| **Opened** | 2018-05-09 |
| **Updated** | 2018-05-10 |

## Body

I found the equations of Motion for a simple cart_pendulum using Kane's method. I have linearized the equations but in A Matrix there are second derivatives of q ! screenshots captured)
Hier is my code to linearize the equations : (It's actually like in the human_standing tutorial )
linearizer = Kane.to_linearizer()
op_point=[equilibrium_dict, parameter_dict]
linearizer.r=sm.Matrix(specified)
A, B= linearizer.linearize(op_point=op_point,  A_and_B=True)
![selection_001](https://user-images.githubusercontent.com/32224317/39816637-19bceef2-539c-11e8-889c-f67a200eba76.png)
![selection_002](https://user-images.githubusercontent.com/32224317/39816642-1b44fada-539c-11e8-892b-eeab8678f742.png)


