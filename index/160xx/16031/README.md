# 16031: Simplification of solution sets in solveset with trigonometric equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16031](https://github.com/sympy/sympy/issues/16031) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-02-20 |
| **Updated** | 2019-05-22 |

## Body

Solving `solveset_real(sin(x) - cos(x), x)` gives
```
⎧        5⋅π        ⎫   ⎧        π        ⎫
⎨2⋅n⋅π + ─── | n ∊ ℤ⎬ ∪ ⎨2⋅n⋅π + ─ | n ∊ ℤ⎬
⎩         4         ⎭   ⎩        4        ⎭
```
![image](https://user-images.githubusercontent.com/8114497/53093299-52222480-3517-11e9-9213-f9a4b6218bc1.png)

Clearly this can be simplified to:
```
⎧      π        ⎫
⎨n⋅π + ─ | n ∊ ℤ⎬
⎩      4        ⎭
```
![image](https://user-images.githubusercontent.com/8114497/53093282-4898bc80-3517-11e9-8f4f-d9e50ec8620b.png)

Also, sometimes one part of a solution looks like 
```
              ⎛        ___________    ⎞      
2⋅n⋅π + 2⋅atan⎝-√5 + ╲╱ -2⋅√5 + 5  + 1⎠ + 2⋅π
```
![image](https://user-images.githubusercontent.com/8114497/53093259-420a4500-3517-11e9-9f90-c95d30a78edf.png)

where the final term  2⋅π can be removed as it is part of a different n.

I believe that this type of simplifications can be explicitly tried inside `_solve_trig1`and `_solve_trig2` in `solveset.py`
