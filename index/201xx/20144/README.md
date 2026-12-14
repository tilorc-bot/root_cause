# 20144: simplify does not simplify Abs(cos(x)**2-cos(y)**2+1)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20144](https://github.com/sympy/sympy/issues/20144) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-09-25 |
| **Updated** | 2021-09-16 |

## Body

x = symbols('x', real=True)
y = symbols('y', real=True)

ex = Abs(cos(x)**2-cos(y)**2+1)
simplify(ex) # unsuccessful
simplify(ex.subs(-cos(y)**2+1, sin(y)**2))  # successful
