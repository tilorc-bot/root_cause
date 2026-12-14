# 24134: Get different answers from maximum() when changing float to int

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24134](https://github.com/sympy/sympy/issues/24134) |
| **State** | open |
| **Labels** | `calculus`, `floats`, `solvers.solveset` |
| **Opened** | 2022-10-13 |
| **Updated** | 2023-11-07 |

## Body

I'm using sympy.maximum() to get the maximum value of a formula. Why this happened？

```
import sympy # version 1.11.1
x = sympy.Symbol('x')

# use “2” in the following formula
f = sympy.sympify('sqrt(x*(2 - x))')
print(sympy.maximum(f, x, sympy.S.Reals), f)
# got ”1”


# use “2.0” in the following formula
f = sympy.sympify('sqrt(x*(2.0 - x))')
print(sympy.maximum(f, x, sympy.S.Reals), f)
# got the wrong answer “0“ 
```

<img width="508" alt="image" src="https://user-images.githubusercontent.com/31615295/195552283-b8bcd624-d954-4993-860f-7c57c195097d.png">

