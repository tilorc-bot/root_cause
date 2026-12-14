# 21131: Unable to solve linear differential equation 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21131](https://github.com/sympy/sympy/issues/21131) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2021-03-20 |
| **Updated** | 2021-03-21 |

## Body

I tried to solve this simple equation which can be solved using an integrating factor but I 'm getting these weird results. 
```
t = sm.symbols("t")
T2 = sm.Function("T_2")

eq2 = T2(t).diff(t) - (1.26/4187) *(174 - 86*sm.exp(-2.74*10**(-4*t)) -  T2(t))

sm.dsolve(eq2, ics={T2(0):45}, hint="1st_linear")
```

![image](https://user-images.githubusercontent.com/40588378/111860690-39db9880-896f-11eb-8b03-09ce351fb843.png)

