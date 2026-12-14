# 25507: the solver doesn't work if some equations are multiplied by -1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25507](https://github.com/sympy/sympy/issues/25507) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2023-08-14 |
| **Updated** | 2023-08-14 |

## Body

[Someone on HN](https://news.ycombinator.com/item?id=37106560) drew my attention to this.
If one multiplies some equations by -1, the solver doesn't work anymore.
This happens if `e = P[i]-P[j]` is rewritten as `e = P[j]-P[i]`.

According to Wikipedia this is a [Type 2 elementary row operation](https://en.wikipedia.org/wiki/System_of_linear_equations#Row_reduction) and shouldn't affect the result.

The system of equations is built by the following program.
It should have a unique solution with `yh=9`.
But after the change mentioned above it finds `yh=-3`.

Tested this on the SymPy 1.12 release.

```py
# o,y,p,b,g
from sympy import *
ow,oh,yw,yh,pw,ph,bw,bh,gw,gh = symbols('o_w o_h y_w y_h p_w p_h b_w b_h g_w g_h')
u1 = ow+bw
u2 = yw+pw+bw
u3 = oh+yh
u4 = bh
u5 = oh+gh+ph
u6 = yw+gw+bw
P = [ow*oh,yw*yh,pw*ph,bw*bh,gw*gh]
U=[u1,u2,u3,u4,u5,u6]
l=len(U)
E=[]
E.append(Eq(oh,3))
for i in range(l):
    for j in range(i):
        e = U[i]-U[j]
        E.append(Eq(e,0))
l=len(P)
for i in range(l):
    for j in range(i):
        e = P[i]-P[j]
        E.append(Eq(e,0))
S = solve(E)
print(S)
L = 3 + S[0][yh]
print("L=",L)
```
