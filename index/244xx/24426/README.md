# 24426: Incorrect display of sympy.plot_implicit with sympy.Ne()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24426](https://github.com/sympy/sympy/issues/24426) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2022-12-25 |
| **Updated** | 2023-01-09 |

## Body

``` py 
x = sympy.var('x')
y = sympy.var('y')
ne = sympy.Ne(x**2,1)
ineq1 = x < 3
ineq2 = x <= 3
```
``` py
sympy.plot_implicit( ne, (x, -10, 10),aspect="equal", line_color='#00000044', title=('$'+sympy.latex(ne)+'$'))
# Display as expected
```
<img width="629" alt="スクリーンショット 2022-12-25 22 24 40" src="https://user-images.githubusercontent.com/74919309/209469785-fbc0c997-3d35-421b-bf13-6dc88384f81a.png">

``` py
sympy.plot_implicit( ne & ineq1, (x, -10, 10),aspect="equal", line_color='#00000044', title=('$'+sympy.latex(ne & ineq1)+'$'))
# Display as expected
```
<img width="628" alt="スクリーンショット 2022-12-25 22 24 48" src="https://user-images.githubusercontent.com/74919309/209469809-9ea7bf11-d091-469c-a28b-72a723fe0458.png">


``` py
sympy.plot_implicit( ne & ineq2, (x, -10, 10),aspect="equal", line_color='#00000044', title=('$'+sympy.latex(ne & ineq2)+'$'))
# Display as unexpected
# I want a white line to appear at x= -1, +1
```
<img width="633" alt="スクリーンショット 2022-12-25 22 24 56" src="https://user-images.githubusercontent.com/74919309/209469815-58cadcce-b910-4970-9315-dcdddb8d4595.png">



