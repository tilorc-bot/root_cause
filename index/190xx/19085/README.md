# 19085: Integrate doesn't evaluate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19085](https://github.com/sympy/sympy/issues/19085) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2020-04-07 |
| **Updated** | 2020-04-10 |

## Body

Given example doesn't get evaluated whereas Wolfram gives an answer: https://www.wolframalpha.com/input/?i=integrate%28sqrt%28exp%28x%5E2%29%29%29
```
 In [9]: integrate(sqrt(exp(x**2)))                                                                                                
 Out[9]: 
 ⌠               
 ⎮     _______   
 ⎮    ╱  ⎛ 2⎞    
 ⎮   ╱   ⎝x ⎠    
 ⎮ ╲╱   ℯ      dx
 ⌡


```
