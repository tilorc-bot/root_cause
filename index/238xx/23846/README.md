# 23846: Integral of exp(-1/x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23846](https://github.com/sympy/sympy/issues/23846) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2022-07-28 |
| **Updated** | 2026-01-07 |

## Body

The floating-point approximation of $\displaystyle\int_0^t \mathrm{e}^{-1/x} \mathrm{d}\\\!x$ is given with an imaginary term even though the function is real-valued.

```
>>> integrate(exp(-1/x), (x, 0, t))
t*exp(-1/t) + Ei(exp_polar(I*pi)/t)
>>> _.n(subs={t: 1})
0.148495506775922 + 3.14159265358979*I
```

Also, the definite integral from anything negative to anything non-negative should not converge.

```
>>> integrate(exp(-1/x), (x, -1, 0))
E - Ei(-exp_polar(I*pi))
>>> _.n()
0.823164012103109
```

Version: SymPy 1.10.1 (Python 3.10.4-64-bit)
