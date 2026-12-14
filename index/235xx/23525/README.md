# 23525: Limit output is wrong

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23525](https://github.com/sympy/sympy/issues/23525) |
| **State** | open |
| **Labels** | `limits`, `series` |
| **Opened** | 2022-05-19 |
| **Updated** | 2024-03-25 |

## Body

I was trying to study a problem in Physics, double checking the answers using Sympy and the limit output here is wrong as we can see from the plot.
```
C,M_1,M_2, a = symbols(r"C M_1 M_2 a", positive=True)
k = symbols(r"k", real=True)
expr = 2*C*((M_1+M_2)-sqrt((M_1+M_2)**2-M_1*M_2*(2-2*cos(k*a))))/(2*M_1*M_2)
display(expr)
expr = sqrt(expr)
plot(expr.subs([(M_1,1),(M_2,1.5),(C,1),(a,1)]), (k, -5, 5))
display(limit(diff(expr,k), k, 0, dir='+'))#outputs zero which is clearly not right
