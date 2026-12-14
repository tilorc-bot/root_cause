# 10011: plotting sympy issues axis/orientation display

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10011](https://github.com/sympy/sympy/issues/10011) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2015-10-20 |
| **Updated** | 2019-03-20 |

## Body

Hi, Im plotting a function of two variables in julia, and I know i'm getting the exact form plot that I want,  but when displayed it is displayed as the x-axis were the y-axis so the plot looks like a mess and Im pretty confused now.

Here's the code

x=Sym("x")
y=Sym("y")
g=x^2+0.00001*y
plot_surface(g,(x,-1,1),(y,-2,2))

and here's an image of what I'm getting
![captura de pantalla 2015-10-20 a la s 10 11 18](https://cloud.githubusercontent.com/assets/5346616/10611709/f34365d4-7712-11e5-963e-dc5741a2f745.PNG)

so far I've tried to change the order of the variables, i.e. plot_surface(g,(y,-2,2) ,(x,-1,1)), but still getting the same error:
![captura de pantalla 2015-10-20 a la s 10 13 18](https://cloud.githubusercontent.com/assets/5346616/10611775/3a8282d6-7713-11e5-9849-e783371cb28e.PNG)

