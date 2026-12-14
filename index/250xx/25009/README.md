# 25009: DomainMatrix inv() is too slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25009](https://github.com/sympy/sympy/issues/25009) |
| **State** | open |
| **Labels** | `Performance`, `matrices`, `polys` |
| **Opened** | 2023-04-02 |
| **Updated** | 2023-05-28 |

## Body

``` python 
p, q, r, s, t, u, v, w, x, y = symbols('p, q, r, s, t, u, v, w, x, y', positive=True)

X = Matrix([
    [1/y + 1/w + 1/t + 1/s + 1/p, 0, -1/w, 0, 0, -1/t, 1],
    [0, 1/u + 1/q, -1/q, 0, 0, 0, 0],
    [-1/w, -1/q, 1/w + 1/q + 1/x, -1/x, 0, 0, -1],
    [0, 0, -1/x, 1/r + 1/x, -1/r, 0, 0],
    [0, 0, 0, -1/r, 1/v + 1/r, -1/v, 0],
    [-1/t, 0, 0, 0, -1/v, 1/v + 1/t, 0],
    [1, 0, -1, 0, 0, 0, 0]
])


dM = DomainMatrix.from_Matrix(X)  
                                                                                   
print(dM.to_field().inv())
```
I am not sure how long it takes, I interrupt after 10 minutes.

