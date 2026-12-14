# 14184: radsimp doesn't work on 1/(2**(Rational(1,3)) + 2**(Rational(1,4)))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14184](https://github.com/sympy/sympy/issues/14184) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-02-13 |
| **Updated** | 2018-02-17 |

## Body

```
>>> minimal_polynomial(1/(2**(Rational(1,3)) + 2**(Rational(1,4))), x)
   12       11        10       9       8        7       6      4      3    
8⋅x   - 96⋅x   - 240⋅x   - 32⋅x  + 12⋅x  - 192⋅x  + 24⋅x  - 6⋅x  - 8⋅x  + 1
>>> radsimp(1/(2**(Rational(1,3)) + 2**(Rational(1,4))))
                    11
                    ──
      5/6    3/4    12
-2 - 2    + 2    + 2  
──────────────────────
        3 ___         
    - 2⋅╲╱ 2  + 2     
```

