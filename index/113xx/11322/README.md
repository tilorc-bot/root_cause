# 11322: Convergence conditions for integrals using holonomic functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11322](https://github.com/sympy/sympy/issues/11322) |
| **State** | open |
| **Labels** | `holonomic` |
| **Opened** | 2016-06-29 |
| **Updated** | 2016-06-29 |

## Body

Per #11319, even if we could solve it using holonomic functions, another advantage of the MeijerG integrator is that it returns convergence conditions. Here is an example:

```
In [89]: LaplaceTransform((exp(2*t) - 1)*exp(-b - t)*Heaviside(t)/2, t, s).rewrite(Integral).doit()
Out[89]: 
⎧               -b          -b                                                
⎪              ℯ           ℯ                                                 π
⎪         - ───────── - ──────────           for │periodic_argument(s, ∞)│ ≤ ─
⎪           2⋅(s + 1)   2⋅(-s + 1)                                           2
⎪                                                                             
⎪∞                                                                            
⎨⌠                                                                            
⎪⎮ ⎛ 2⋅t    ⎞  -s⋅t  -b - t                                                   
⎪⎮ ⎝ℯ    - 1⎠⋅ℯ    ⋅ℯ      ⋅Heaviside(t)                                      
⎪⎮ ───────────────────────────────────── dt                                   
⎪⎮                   2                                                        
⎪⌡                                                                            
⎩0                                                                            


                                                                            π 
 ∧ cos(│periodic_argument(s, ∞)│)⋅│s│ - 1 > 0 ∧ │periodic_argument(s, ∞)│ < ─ 
                                                                            2 





                     otherwise                                                





  1    
∧ ─ ≠ 1
  s    










```

It would be nice to know if we can get similar conditions using holonomic functions.

