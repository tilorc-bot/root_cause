# 25137: Integrate returns wrong answer for fourier transform of sinc

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25137](https://github.com/sympy/sympy/issues/25137) |
| **State** | open |
| **Labels** | `integrals.meijerg`, `integrals.transforms` |
| **Opened** | 2023-05-14 |
| **Updated** | 2023-06-02 |

## Body

# Description

When we construct a Fourier integral like `integrate(exp(2*pi*I*a*b)*sinc(a), (a,-oo,oo)).simplify()` directly using the `integrate` function, or when we use the `fourier_transform` function with variables whose assumptions have `real=True`, Sympy returns the wrong answer. However, `fourier_transform` returns an almost correct answer (the returned expression is correct for y!=0) when the variables are not assumed to be real.

It seems the wrong results arise from the `meijerg` method (tested by setting `meijerg=True` in the integrate call). Setting `meijerg=False` just returns the integral unevaluated.

# Example
In an isympy session, consider the following
```
In [1]: a,b = symbols("a b", real=True)

In [2]: integrate(exp(2*pi*I*a*b)*sinc(a), (a,-oo,oo)).simplify() #wrong answer; we expect a scaled version of the Heaviside step function
Out[2]: 
⎧⎧π⋅│b│      ⎛            -1 ⎞                     ⎛    -1         1 ⎞   ⎛             1 ⎞                                                                        
⎪⎪─────  for ⎜b > 0 ∨ b > ───⎟ ∧ (b > 0 ∨ b < 0) ∧ ⎜b > ─── ∨ b < ───⎟ ∧ ⎜b < 0 ∨ b < ───⎟                                                                                              ⎛                       1      ⎞   ⎛                       1      ⎞
⎪⎨  b        ⎝            2⋅π⎠                     ⎝    2⋅π       2⋅π⎠   ⎝            2⋅π⎠  for (│2⋅arg(b) - π│ = π ∨ │2⋅arg(b) - π│ < π) ∧ (│2⋅arg(b) + π│ = π ∨ │2⋅arg(b) + π│ < π) ∧ ⎜│2⋅arg(b) + π│ < π ∨ ───── ≠ 4⎟ ∧ ⎜│2⋅arg(b) - π│ < π ∨ ───── ≠ 4⎟
⎪⎪                                                                                                                                                                                      ⎜                      2  2    ⎟   ⎜                      2  2    ⎟
⎪⎩  0                                        otherwise                                                                                                                                  ⎝                     π ⋅b     ⎠   ⎝                     π ⋅b     ⎠
⎪                                                                                                                                                         
⎨                                ∞                                                                                                                        
⎪                                ⌠                                                                                                                        
⎪                                ⎮   2⋅ⅈ⋅π⋅a⋅b                                                                                                            
⎪                                ⎮  ℯ         ⋅sinc(a) da                                                                                                              otherwise                                                                           
⎪                                ⌡                                                                                                                        
⎪                                -∞                                                                                                                       
⎩                                                                                                                                                         

In [3]: fourier_transform(sinc(a), a, b).simplify() #wrong answer
Out[3]: 
⎧π⋅│b│          -1         1         
⎪─────  for b > ─── ∧ b < ─── ∧ b ≠ 0
⎨  b            2⋅π       2⋅π        
⎪                                    
⎩  0              otherwise          

In [4]: fourier_transform(sinc(x), x, y).simplify() #almost correct answer (y!=0 should not be there in the condition) is found when the variables do not have the assumption real=True
Out[4]: 
⎧           -1         1         
⎪π  for y > ─── ∧ y < ─── ∧ y ≠ 0
⎨           2⋅π       2⋅π        
⎪                                
⎩0            otherwise    
```

# Software versions
Sympy: 1.12
Python: 3.11.3
OS: Arch Linux
