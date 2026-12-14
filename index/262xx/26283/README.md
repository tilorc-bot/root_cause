# 26283: Integration bug

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26283](https://github.com/sympy/sympy/issues/26283) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2024-02-27 |
| **Updated** | 2024-03-04 |

## Body

This is with sympy 1.12 (Python 3.9.9-64-bit)

```
In [2]: A=symbols('A')

In [3]: simplify(integrate(cos(t)/(A-cos(t))/2/pi,(t,0,2*pi)))
Out[3]: 
⎧-1  for A = -1
⎪                
⎨ ∞    for A = 1 
⎪                
⎩-1  otherwise 
```

The correct answer is   |A|/sqrt(A^2-1)-1 if |A| > 1, otherwise does not converge.

