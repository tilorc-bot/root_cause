# 23069: integrate(r**4*sqrt(1 - r**2), (r, 0, 1)) gives incorrect result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23069](https://github.com/sympy/sympy/issues/23069) |
| **State** | open |
| **Labels** | `integrals`, `integrals.meijerg` |
| **Opened** | 2022-02-12 |
| **Updated** | 2026-09-05 |

## Body

`integrate(r**4*sqrt(1 - r**2), (r, 0, 1))` gives `Integral(Piecewise((-I*r**8/(6*(r**2 - 1)**(3/2)) + 7*I*r**6/(6*sqrt(r**2 - 1)) + 5*I*r**6/(24*(r**2 - 1)**(3/2)) - 25*I*r**4/(24*sqrt(r**2 - 1)) + I*r**4/(48*(r**2 - 1)**(3/2)) - I*r**2/(16*sqrt(r**2 - 1)) - I*r**2/(16*(r**2 - 1)**(3/2)), r**2 > 1), (-r**8/(6*(1 - r**2)**(3/2)) - 7*r**6/(6*sqrt(1 - r**2)) + 5*r**6/(24*(1 - r**2)**(3/2)) + 25*r**4/(24*sqrt(1 - r**2)) + r**4/(48*(1 - r**2)**(3/2)) + r**2/(16*sqrt(1 - r**2)) - r**2/(16*(1 - r**2)**(3/2)), True)), (r, 0, 1))` as the result but it should be `pi/32`.
![image](https://user-images.githubusercontent.com/63547155/153725856-b7a64d43-62cf-42b4-a103-59f1dc4d9508.png)

This results in incorrect result for #19639 
