# 15995: Dsolve system returns flattened solution list for non-unique solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15995](https://github.com/sympy/sympy/issues/15995) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2019-02-15 |
| **Updated** | 2020-07-30 |

## Body

When `dsolve` solves a system of ODEs and finds multiple solution it returns a list `[x1(t), y1(t), x2(t), y2(t), ...]`. This should really be a list of lists as in `[[x1(t), y1(t)], [x2(t), y2(t)], ...]` or a list of dicts or sets or something.

I don't know if it's just done in one particular solver but it is tested: [https://github.com/sympy/sympy/blob/38174f7373a86ac92527dd7120cd92c668a38560/sympy/solvers/tests/test_ode.py#L395](https://github.com/sympy/sympy/blob/38174f7373a86ac92527dd7120cd92c668a38560/sympy/solvers/tests/test_ode.py#L395)


```julia
In [2]: x, y = symbols('x y', cls=Function)                                                                                                                   

In [3]: eq = [Eq(diff(x(t),t),x(t)*y(t)**3), Eq(diff(y(t),t),y(t)**5)]                                                                                        

In [4]: eq                                                                                                                                                    
Out[4]: 
⎡d                3     d           5   ⎤
⎢──(x(t)) = x(t)⋅y (t), ──(y(t)) = y (t)⎥
⎣dt                     dt              ⎦

In [5]: dsolve(eq)                                                                                                                                            
Out[5]: 
⎡                  1                                                     -1                                                    -ⅈ                           
⎢           ────────────────                                       ────────────────                                      ────────────────                   
⎢               ____________                                           ____________                                          ____________                   
⎢              ╱    -1                                                ╱    -1                                               ╱    -1                         
⎢           4 ╱  ──────────               ____________             4 ╱  ──────────              ____________             4 ╱  ──────────                 ___
⎢           ╲╱   4⋅C₂ + 4⋅t              ╱    -1                   ╲╱   4⋅C₂ + 4⋅t             ╱    -1                   ╲╱   4⋅C₂ + 4⋅t                ╱   
⎢x(t) = C₁⋅ℯ                , y(t) = -4 ╱  ────────── , x(t) = C₁⋅ℯ                , y(t) = 4 ╱  ────────── , x(t) = C₁⋅ℯ                , y(t) = -ⅈ⋅4 ╱  ──
⎣                                     ╲╱   4⋅C₂ + 4⋅t                                       ╲╱   4⋅C₂ + 4⋅t                                          ╲╱   4⋅

                             ⅈ                                   ⎤
                      ────────────────                           ⎥
                          ____________                           ⎥
                         ╱    -1                                 ⎥
_________             4 ╱  ──────────                ____________⎥
 -1                   ╲╱   4⋅C₂ + 4⋅t               ╱    -1      ⎥
──────── , x(t) = C₁⋅ℯ                , y(t) = ⅈ⋅4 ╱  ────────── ⎥
C₂ + 4⋅t                                         ╲╱   4⋅C₂ + 4⋅t ⎦

In [9]: from sympy.solvers.ode import classify_sysode                                                                                                         

In [10]: classify_sysode(eq)                                                                                                                                  
Out[10]: 
{'no_of_equation': 2,
 'eq': [-x(t)*y(t)**3 + Derivative(x(t), t), -y(t)**5 + Derivative(y(t), t)],
 'func': [x(t), y(t)],
 'order': {x(t): 1, y(t): 1},
 'func_coeff': {(0, x(t), 0): -y(t)**3,
  (0, x(t), 1): 1,
  (0, y(t), 0): 0,
  (0, y(t), 1): 0,
  (1, x(t), 0): 0,
  (1, x(t), 1): 0,
  (1, y(t), 0): 0,
  (1, y(t), 1): 1},
 'is_linear': False,
 'type_of_equation': 'type1'}
```
