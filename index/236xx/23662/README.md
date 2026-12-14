# 23662: Solve slow for system of polynomial equations with logs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23662](https://github.com/sympy/sympy/issues/23662) |
| **State** | open |
| **Labels** | `Performance`, `solvers`, `solvers.solve` |
| **Opened** | 2022-06-21 |
| **Updated** | 2022-10-05 |

## Body

I try to solve symbolic equations, but the script runs few hours without results.
The following are varibles and equations.
K_1, K_2,K_3 and p_CH3CH2CH3 are all symbolic constants.

Variables:
```
[theta_0, theta_1, theta_2, s_0]
```
Equations:
```
[Eq(s_0, -theta_0 - theta_1 - theta_2 + 1.0),
Eq(log(K_1*p_CH3CH2CH3*s_0**2), log(theta_0*theta_2)),
Eq(log(K_2*s_0*theta_0), log(theta_1*theta_2)),
Eq(log(K_3*theta_1), log(p_CH3CHCH2*s_0))] 
```
