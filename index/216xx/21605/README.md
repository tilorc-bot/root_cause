# 21605: Double integrals problem

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21605](https://github.com/sympy/sympy/issues/21605) |
| **State** | open |
| **Labels** | `core.evalf`, `integrals` |
| **Opened** | 2021-06-13 |
| **Updated** | 2023-09-02 |

## Body

#21533 
Hi guys. I want to solve a double integral formula with 'sympy' that is
```
I =  sy.Integral(exp(((0.236-1/z1)*(-0.488 + 0.5/z2 + 0.415/z1)+ (0.892-1/z1)*(-0.544 + 0.415/z2 + 0.5/z1)))*1/(z1**2) * 1/(z2**2), (z1,0,1),(z2,0,1))
```
I want to know the value calculated 'I' but it goes like this
![image](https://user-images.githubusercontent.com/84957780/121799256-02c30d80-cc66-11eb-96e1-8f4b3b144040.png)

which command do I have to use ? or Can't the expression itself be calculated?

Thanks for your helps
