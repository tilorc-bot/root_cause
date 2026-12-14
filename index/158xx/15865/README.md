# 15865: Equation solver unable to handle summations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15865](https://github.com/sympy/sympy/issues/15865) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2019-01-27 |
| **Updated** | 2023-12-11 |

## Body

Equation solvers cannot handle expressions with summations, for example:
```
  N                   
 ____                 
 ╲                    
  ╲   -(2⋅μ - 2⋅x[i]) 
   ╲  ────────────────
   ╱           2      
  ╱         2⋅σ       
 ╱                    
 ‾‾‾‾                 
i = 0                 
```
that is,
```
>>> expr = Sum(-(2*mu - 2*x[i])/(2*sigma**2), (i, 0, N))
>>> solve(expr, mu)
[]
>>> solveset(expr, mu)
⎧              N                    ⎫
⎪             ____                  ⎪
⎪             ╲                     ⎪
⎪              ╲   -2⋅μ + 2⋅x[i]    ⎪
⎪               ╲  ─────────────    ⎪
⎨μ | μ ∊ ℂ ∧    ╱          2     = 0⎬
⎪              ╱        2⋅σ         ⎪
⎪             ╱                     ⎪
⎪             ‾‾‾‾                  ⎪
⎪            i = 0                  ⎪
⎩                                   ⎭
```
