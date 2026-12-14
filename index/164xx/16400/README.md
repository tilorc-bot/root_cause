# 16400: dsolve constantsimp should recognised cse style simplification

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16400](https://github.com/sympy/sympy/issues/16400) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-03-23 |
| **Updated** | 2026-11-05 |

## Body

This example ODE is solved by dsolve but the constants can be simplified:
```julia
In [2]: eqn = Eq(x*Derivative(f(x), x)**2 + Derivative(f(x), x, 2))                                                                            

In [3]: dsolve(eqn, f(x))                                                                                                                      
Out[3]: 
                _____    ⎛         _____    ⎞       _____    ⎛       _____    ⎞
               ╱ -1      ⎜        ╱ -1      ⎟      ╱ -1      ⎜      ╱ -1      ⎟
f(x) = C₁ -   ╱  ─── ⋅log⎜- C₂⋅  ╱  ───  + x⎟ +   ╱  ─── ⋅log⎜C₂⋅  ╱  ───  + x⎟
            ╲╱    C₂     ⎝     ╲╱    C₂     ⎠   ╲╱    C₂     ⎝   ╲╱    C₂     ⎠
```
The repeated `sqrt(-1/C2)` is a clear sign that simplification is possible but `constantsimp` doesn't check for it.

A nicer solution is:
```julia
In [8]: dsolve(eqn, f(x)).subs(Symbol('C2'), -1/Symbol('C3', positive=True)**2)                                                                
Out[8]: 
                  ⎛    1 ⎞         ⎛    1 ⎞
f(x) = C₁ + C₃⋅log⎜x - ──⎟ - C₃⋅log⎜x + ──⎟
                  ⎝    C₃⎠         ⎝    C₃⎠
```
