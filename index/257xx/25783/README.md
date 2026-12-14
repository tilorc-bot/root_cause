# 25783: The assumption may have been ignored

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25783](https://github.com/sympy/sympy/issues/25783) |
| **State** | open |
| **Labels** | `core`, `solvers.solve` |
| **Opened** | 2023-10-11 |
| **Updated** | 2024-01-13 |

## Body

I am trying to sympy a solution to an electrical problem. I qualify the variables as positive real numbers that satisfy an equation with complex numbers, and hope to eventually represent L and Q in terms of other variables. sympy, however, seems to treat L as the only variable worth solving and express it in terms of complex numbers.

If I go further and solve the equation for L, I will get a reasonable result that does not contain complex numbers.

This confused me, as sympy seemed to ignore the limitation that the variable should be positive real.
```
In [3]: R1, R2, R3, r, C, L, Q, w0 = sp.symbols('R1, R2, R3, r, C, L, Q, w0', positive=True)

In [4]: Zl = w0*L/Q + I*w0*L

In [5]: V0 = R2/(R1*(r+1/(I*w0*C))/(R1+r+1/(I*w0*C))+R2)

In [6]: V1 = V0/(r*I*w0*C+1) + r/(r+1/(I*w0*C))

In [7]: V2 = Zl/(R3+Zl)

In [8]: ans = sp.solve(V1-V2, Q, L)

In [9]: print(ans)
[(Q, Q*R3*(C*R1*R2*w0 + C*R1*r*w0 + C*R2*r*w0 - I*R2)/(R1*w0*(Q - I)))]

In [10]: expr = ans[0][1]

In [11]: sp.solve(expr-L, Q, L)
Out[11]: [(C*w0*(R1*R2 + R1*r + R2*r)/R2, C*R3*(R1*R2 + R1*r + R2*r)/R1)]
```
