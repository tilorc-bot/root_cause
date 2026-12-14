# 30374: integrate 1/sqrt(x+1/x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30374](https://github.com/sympy/sympy/issues/30374) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-08-31 |
| **Updated** | 2026-11-27 |

## Body

SymPy cannot do this integral directly

$$
\int \frac{1}{\sqrt{x+\frac{1}{x}}} dx,
$$


but it can through an intermediate step, which is multiplying the denominator and numerator by sqrt(x), so the integral becomes

$$
\int \frac{\sqrt{x}}{\sqrt{x^2+1}} dx.
$$

```python
In [7]: integrate(1/sqrt(x + 1/x), x)
Out[7]: 
⌠               
⎮      1        
⎮ ─────────── dx
⎮     _______   
⎮    ╱     1    
⎮   ╱  x + ─    
⎮ ╲╱       x    
⌡               

In [8]: integrate(sqrt(x)/sqrt(x**2 + 1), x)
Out[8]: 
 3/2         ┌─  ⎛1/2, 3/4 │  2  ⅈ⋅π⎞
x   ⋅Γ(3/4)⋅ ├─  ⎜         │ x ⋅ℯ   ⎟
            2╵ 1 ⎝  7/4    │        ⎠
─────────────────────────────────────
              2⋅Γ(7/4)               
```

This result is similar to that of WolframAlpha:

<img width="1040" height="204" alt="Image" src="https://github.com/user-attachments/assets/aaf9d491-bd30-4c49-a287-721143432467" />

