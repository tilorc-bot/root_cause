# 7621: solve complex valued LSE

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7621](https://github.com/sympy/sympy/issues/7621) |
| **State** | open |
| **Labels** | `solvers`, `solvers.solve` |
| **Opened** | 2014-06-20 |
| **Updated** | 2020-03-08 |

## Body

``` py
from sympy import Eq, solve, symbols
from IPython.display import display_latex

n1, n2, A, B, C, D = symbols('n_1, n_2, A, B, C, D', real=True)
t11, t12, t21, t22 = symbols('t_11, t_12, t_21, t_22', complex=True) # 4 components of a complex valued 2x2 matrix
e1, e2 = symbols('e_1, e_2,', complex=True)

eq1 = Eq(A * e1 + B / e1,
         C * e2 + D / e2)
eq2 = Eq(n1 * (A * e1 - B / e1), 
         n2 * (C * e2 - D / e2))
eq3 = Eq(C, t11 * A + t12 * B)
eq4 = Eq(D, t21 * A + t22 * B)

display_latex(eq1)
display_latex(eq2)
display_latex(eq3)
display_latex(eq4)
```

![screenshot-1](https://cloud.githubusercontent.com/assets/206581/3344962/a6208344-f8b1-11e3-8e38-fa3b873d0692.png)

The goal is to determine all components of the matrix T: `(t11, t12, t21, t22)`. It is required that the components T must not depend on `A,B,C,D`.

``` py
solve([eq1, eq2, eq3, eq4], t11, t12, t21, t22) 
#outputs
{t_11: (-B*t_12 + C)/A, t_21: (-B*t_22 + D)/A}
#expected output
{t_11: 1/2 * (1 + n1/n2) *e1/e2, t_22: ....} # solution must not contain [A,B,C,D]
```

