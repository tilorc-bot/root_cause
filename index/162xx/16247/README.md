# 16247: From Diffential equation to State Space

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16247](https://github.com/sympy/sympy/issues/16247) |
| **State** | open |
| **Labels** | `Enhancement`, `Uncategorised` |
| **Opened** | 2019-03-13 |
| **Updated** | 2025-03-21 |

## Body

Hi is it possible to use sympy to create matrixs of a state space model starting from system of Equations?

X_dot  = A * X + B * U
Y = C * X + D * U 

Like from:

dT_1/dt = -T_1/(R_1*C_1) + T_2 /(R_1*C_1) + Q/C_1

dT_2/dt = -T_2/(R_1*C_1) - T_2/(R_2*C_2) + T_1/(R_1*C_2) + T_a/(R_2*C_2)

Having T_dot = A * T + B * U and y =  C * T where: 

T_dot = [dT_1/dt, dT_2/dt]

A = [[ -1/(R_1*C_1) , 1/(R_1*C_1)] , [ 1/(R_1*C_2) , - (1/(R_1*C_1) + 1/(R_2*C_2)) ]]

T= [ T_1 ,  T_2 ]

B =  [ [ 1/C_1 , 0 ] , [ 0 , 1/(R1*C2) ] ]

U = [ Q , T_a ]

C = [ 1 , 0 ]

Tnx for advices!
