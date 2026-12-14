# 14258: Rationalizing instead of taking LCM of the Denominator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14258](https://github.com/sympy/sympy/issues/14258) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2018-02-18 |
| **Updated** | 2019-02-26 |

## Body

```
>> pprint(solve(x**3 + 3*x + 2, x)[-1])
  3 ____________                 
  ╲╱ 27 + 27⋅√2          3       
- ────────────── + ──────────────
        3          3 ____________
                   ╲╱ 27 + 27⋅√2 
>> pprint(simplify(solve(x**3 + 3*x + 2, x)[-1])          
          2/3    
- (1 + √2)    + 1
─────────────────
    3 ________   
    ╲╱ 1 + √2 
```

             
Obtaining the real root:    
x^3 + 2 = 3 (-1) x    
x^3 + (1 - √2) + (1 + √2) = 3 (-1) x     
x + (1 - √2)^(1/3) + (1 + √2)^(1/3) = 0      
x = (√2 - 1)^(1/3) - (√2 + 1)^(1/3)     
      
The real root of the cubic equation be simplified to the above value, which should be obtained by reducing both terms (in the output of solve, cancelling 3) and rationalizing the second term instead of combining with first directly (taking LCM of denominator).    
    
Updated the comment on @Roland-Sands suggestion.
