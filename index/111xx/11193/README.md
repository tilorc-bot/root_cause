# 11193: Poor simplification of certain complex fractions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11193](https://github.com/sympy/sympy/issues/11193) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2016-06-04 |
| **Updated** | 2019-03-16 |

## Body

The following piece of code performs a simplification of a certain complex matrix by matching its entries to a table of known values:

``` python
import sympy as sp
from sympy import Matrix, sqrt, I, Rational

# cube root of 1
omega = -Rational(1, 2) + sqrt(3) / 2 * I
w = sp.symbols('w')


known = {
    -I                  : -I,
    omega               : w,
    omega**2            : w**2,
    omega - I           : w - I,
    omega*I + 1         : I*w + 1,
    -I*omega            : -I*w,
    omega**2 - omega*I  : w**2 - I*w,
    omega - omega**2*I  : w - I*w**2,
    omega + omega**2*I  : w + I*w**2,
    -omega**2 - I       : -w**2 - I,
    -omega**2*I         : -I*w**2,
    -omega**2*I + 1     : -I*w**2 + 1,
    omega**2 + omega*I  : w**2 + I*w,
    -omega - omega**2*I : -w - I*w**2,
    -omega + omega**2*I : -w + I*w**2,
}


for k, v in known.items():
    assert sp.simplify(k - v.subs(w, omega)) == 0
print('all ok')


def fix(v):
    if v in (1, -1):
        return v
    for k in known.keys():
        if sp.simplify(v - k) == 0:
            return known[k]
    return v


def fix_matrix(m):
    for i in range(6):
        for j in range(6):
            m[i, j] = fix(m[i, j])


B = Matrix([[sqrt(3)/2 + I/2, (1 + sqrt(3)*I)/(1 + sqrt(3)*I + 2*I), -1,
  2*I/(-sqrt(3) - 1 + I + sqrt(3)*I), (-sqrt(3) + 2 - 3*I +
     2*sqrt(3)*I)/(-sqrt(3) + 1 - I + sqrt(3)*I), (-2 - sqrt(3) +
     I)/(sqrt(3) + 2 + I)], [(-1 - sqrt(3)*I + 2*I)/(sqrt(3) - I), -Rational(1, 2)
      - sqrt(3)*I/2, -sqrt(3)/2 + 1 + I/2, -Rational(1, 2) +
   sqrt(3)*I/2, (1 - 2*I + sqrt(3)*I)/(sqrt(3) + I),
  1], [-1, -Rational(1, 2) + sqrt(3)/2 - sqrt(3)*I/2 + I/2,
  2*(-2 + sqrt(3))/(-sqrt(3) + 1 - I + sqrt(3)*I), -I, (1 - 2*I +
     sqrt(3)*I)/(-sqrt(3) + 2 + I), (sqrt(3) + I)/(-2 - sqrt(3) +
     I)], [-Rational(1, 2) + sqrt(3)/2 - sqrt(3)*I/2 + I/2,
  1, -Rational(1, 2) + sqrt(3)/2 - sqrt(3)*I/2 + I/2,
  1, -Rational(1, 2) + sqrt(3)/2 - sqrt(3)*I/2 + I/2, 1], [-I,
  2/(-sqrt(3) + 1 - I + sqrt(3)*I), (sqrt(3) + 2 - 2*sqrt(3)*I -
     3*I)/(sqrt(3) + 2 - I), 1,
  1, (-sqrt(3) + 2 - I)/(-2*sqrt(3) + 3 - sqrt(3)*I +
     2*I)], [1, -(sqrt(3) + I)/(-sqrt(3) + 2 + I), (sqrt(3) + 2 +
     I)/(-1 + sqrt(3)*I + 2*I), (1 + sqrt(3)*I)/(-1 - 2*I +
     sqrt(3)*I), Rational(1, 2) + sqrt(3)/2 - sqrt(3)*I/2 - I/2, 1]])


sp.pprint(B, wrap_line=False, use_unicode=False)

fix_matrix(B)

sp.pprint(B, wrap_line=False, use_unicode=False)

```

Output:

```
all ok
[          ___                           ___                                                                       ___                 ___                  ___            ]
[        \/ 3    I                 1 + \/ 3 *I                                                 2*I             - \/ 3  + 2 - 3*I + 2*\/ 3 *I         -2 - \/ 3  + I        ]
[        ----- + -              -----------------                  -1               -------------------------  -----------------------------         --------------        ]
[          2     2                    ___                                               ___             ___          ___             ___               ___                 ]
[                               1 + \/ 3 *I + 2*I                                   - \/ 3  - 1 + I + \/ 3 *I    - \/ 3  + 1 - I + \/ 3 *I           \/ 3  + 2 + I         ]
[                                                                                                                                                                          ]
[          ___                            ___                    ___                              ___                            ___                                       ]
[   -1 - \/ 3 *I + 2*I              1   \/ 3 *I                \/ 3        I                1   \/ 3 *I              1 - 2*I + \/ 3 *I                                     ]
[   ------------------            - - - -------              - ----- + 1 + -              - - + -------              -----------------                      1              ]
[         ___                       2      2                     2         2                2      2                       ___                                             ]
[       \/ 3  - I                                                                                                        \/ 3  + I                                         ]
[                                                                                                                                                                          ]
[                                   ___     ___                         ___                                                      ___                     ___               ]
[                             1   \/ 3    \/ 3 *I   I          -4 + 2*\/ 3                                           1 - 2*I + \/ 3 *I                 \/ 3  + I           ]
[           -1              - - + ----- - ------- + -   -------------------------              -I                    -----------------               --------------        ]
[                             2     2        2      2       ___             ___                                           ___                               ___            ]
[                                                       - \/ 3  + 1 - I + \/ 3 *I                                     - \/ 3  + 2 + I                -2 - \/ 3  + I        ]
[                                                                                                                                                                          ]
[        ___     ___                                            ___     ___                                              ___     ___                                       ]
[  1   \/ 3    \/ 3 *I   I                                1   \/ 3    \/ 3 *I   I                                  1   \/ 3    \/ 3 *I   I                                 ]
[- - + ----- - ------- + -              1               - - + ----- - ------- + -               1                - - + ----- - ------- + -                  1              ]
[  2     2        2      2                                2     2        2      2                                  2     2        2      2                                 ]
[                                                                                                                                                                          ]
[                                                        ___           ___                                                                               ___               ]
[                                       2              \/ 3  + 2 - 2*\/ 3 *I - 3*I                                                                   - \/ 3  + 2 - I       ]
[           -I              -------------------------  ---------------------------              1                            1                -----------------------------]
[                               ___             ___             ___                                                                                 ___         ___        ]
[                           - \/ 3  + 1 - I + \/ 3 *I         \/ 3  + 2 - I                                                                   - 2*\/ 3  + 3 - \/ 3 *I + 2*I]
[                                                                                                                                                                          ]
[                                      ___                     ___                              ___                     ___     ___                                        ]
[                                  - \/ 3  - I               \/ 3  + 2 + I                1 + \/ 3 *I             1   \/ 3    \/ 3 *I   I                                  ]
[            1                   ---------------           ------------------          ------------------         - + ----- - ------- - -                   1              ]
[                                    ___                          ___                               ___           2     2        2      2                                  ]
[                                - \/ 3  + 2 + I           -1 + \/ 3 *I + 2*I          -1 - 2*I + \/ 3 *I                                                                  ]
[              2                    2                        2   ]
[  -I*w     - w  - I       -1      w  - I*w  I*w + 1     -I*w    ]
[                                                                ]
[               2           2                 2                  ]
[ w - I        w       - I*w  + 1     w      w  - I*w      1     ]
[                                                                ]
[            2             2                                2    ]
[   -1      w  - I*w    I*w  + w      -I        -I     - I*w  - w]
[                                                                ]
[ 2                      2                    2                  ]
[w  - I*w      1        w  - I*w      1      w  - I*w      1     ]
[                                                                ]
[            2             2                                2    ]
[   -I      w  + I*w    I*w  - w      1         1      - I*w  + w]
[                                                                ]
[               2                   2           2                ]
[   1      - I*w  + w      -I      w  + I*w  I*w  - w      1     ]
```

(For some reason, unicode output was not aligned properly when I copy-pasted it here. This probably has something to do with the character `ⅈ`)

The `B` matrix was passed through `sp.simplify` before I entered it here. However, notice how `B[2, 4]` becomes `-I`. Furthermore, notice how many of these fractions become simpler when represented as `a + bi`. Perhaps the simplifier should have a special case for complex fractions, where it would multiply the numerator and the denominator by the complex conjugate of the denominator, thus converting the fraction into the `a + bi` form?

