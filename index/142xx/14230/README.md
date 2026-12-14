# 14230: Sums of matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14230](https://github.com/sympy/sympy/issues/14230) |
| **State** | open |
| **Labels** | `concrete`, `matrices` |
| **Opened** | 2018-02-16 |
| **Updated** | 2026-11-23 |

## Body

```
>>> A = diag(I/2, -I/3)
>>> Sum(n*A**n, (n, 0, oo)).doit()
⎡    ⅈ                 ⎤
⎢──────────      0     ⎥
⎢         2            ⎥
⎢  ⎛    ⅈ⎞             ⎥
⎢2⋅⎜1 - ─⎟             ⎥
⎢  ⎝    2⎠             ⎥
⎢                      ⎥
⎢               -ⅈ     ⎥
⎢    0       ──────────⎥
⎢                     2⎥
⎢              ⎛    ⅈ⎞ ⎥
⎢            3⋅⎜1 + ─⎟ ⎥
⎣              ⎝    3⎠ ⎦
```
I think the terms should be rewritten, in the form
```
>>> expand(radsimp(I/(2*(1 - I/2)**2)))
8    6⋅ⅈ
- ── + ───
  25    25
```

```
>>> A = diag(a, b)
>>> Sum(A**n, (n, 0, oo)).doit()
⎡⎧   1                                         ⎤
⎢⎪ ──────   for │a│ < 1                        ⎥
⎢⎪ -a + 1                                      ⎥
⎢⎪                                             ⎥
⎢⎪  ∞                                          ⎥
⎢⎪ ___                                         ⎥
⎢⎨ ╲                               0           ⎥
⎢⎪  ╲    n                                     ⎥
⎢⎪  ╱   a    otherwise                         ⎥
⎢⎪ ╱                                           ⎥
⎢⎪ ‾‾‾                                         ⎥
⎢⎪n = 0                                        ⎥
⎢⎩                                             ⎥
⎢                                              ⎥
⎢                        ⎧   1                 ⎥
⎢                        ⎪ ──────   for │b│ < 1⎥
⎢                        ⎪ -b + 1              ⎥
⎢                        ⎪                     ⎥
⎢                        ⎪  ∞                  ⎥
⎢                        ⎪ ___                 ⎥
⎢          0             ⎨ ╲                   ⎥
⎢                        ⎪  ╲    n             ⎥
⎢                        ⎪  ╱   b    otherwise ⎥
⎢                        ⎪ ╱                   ⎥
⎢                        ⎪ ‾‾‾                 ⎥
⎢                        ⎪n = 0                ⎥
⎣                        ⎩                     ⎦
```
I think the answer should be of the form
```
⎡  1           ⎤
⎢──────    0   ⎥
⎢-a + 1        ⎥                          if |a| < 1 and |b| < 1
⎢              ⎥
⎢          1   ⎥
⎢  0     ──────⎥
⎣        -b + 1⎦


  The sum does not exist otherwise
```

```
>>> A = diag(1/sqrt(2), pi/4)
>>> Sum(A**n, (n, 0, oo)).doit()
⎡   1             ⎤
⎢────────     0   ⎥
⎢  √2             ⎥
⎢- ── + 1         ⎥
⎢  2              ⎥
⎢                 ⎥
⎢             1   ⎥
⎢   0      ───────⎥
⎢            π    ⎥
⎢          - ─ + 1⎥
⎣            4    ⎦
```

I think `1/(-sqrt(2)/2 + 1)` should be radsimped

