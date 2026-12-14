# 11169: Integrals involving symbolic Beta distributions hang

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11169](https://github.com/sympy/sympy/issues/11169) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-05-26 |
| **Updated** | 2021-09-09 |

## Body

I was playing with the beta distribution.
`integrate(x**(a-1)*(1-x)**(b-1), (x, 0, 1))`

wolframalpha gives `(Γ(a) Γ(b))/(Γ(a+b))`
sympy hangs on calculating it.

I started with the 
`integrate(x**(a - 1)*(-x + 1)**(b - 1)*(x**(i*y/(-y + 1) + j*(-y + 1)/y) + (-x + 1)**(i*(-y + 1)/y + j*y/(-y + 1))), (x, 0, 1))` so the `class beta` is not solve it.

Python 2.7 64bit
Sympy 1.0

