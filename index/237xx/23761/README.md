# 23761: Piecewise Convolution Yields Overlapping Cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23761](https://github.com/sympy/sympy/issues/23761) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals`, `simplify` |
| **Opened** | 2022-07-12 |
| **Updated** | 2022-07-19 |

## Body

The convolution shown below of two piecewise functions appears to result in overlapping cases with varying degrees of severity, depending on the sympy version:
- 1.7<=1.9 one overlapping case
- 1.10.1  multiple overlapping case

### Code

```
from sympy import oo, symbols, integrate, Piecewise, Max, Min, pprint

x = symbols("x", real=True)
y = symbols("y", real=True)

f = Piecewise((1/(-Max(0, y) + Min(1, y + 1)), (x <= -Max(0, y)) & (x >= -Min(1, y + 1))), (0, True))
g = Piecewise((1, (x >= 0) & (x <= 1)), (0, True))

tau = symbols('tau', real=True)
pprint(integrate(f.subs(x, tau) * g.subs(x, x - tau), (tau, -oo, +oo)), use_unicode=False)
```

### Output for 1.7<=1.9

Overlapping case `y=0` and `y ≤ 0`.

```
/        -Max(-1, x - 1) + Max(-1, x - 1, Min(0, x))           for y = 0 
|                                                                        
|  Max(-1, x - 1, -y - 1)   Max(-1, x - 1, -y - 1, Min(0, x))            
|- ---------------------- + ---------------------------------  for y <= 0
<          y + 1                          y + 1                          
|                                                                        
|        Max(-1, x - 1)   Max(-1, x - 1, Min(0, x, -y))                  
|      - -------------- + -----------------------------        otherwise 
\            1 - y                    1 - y                                             
```


### Output for 1.10

Multiple cases overlapping at `y = 0`.

```
/          -Max(-1, x - 1) + Max(-1, x - 1, Min(0, x))                 for y = 0
|                                                                             
|-Max(-1, x - 1, -y - 1) + Max(-1, x - 1, -y - 1, Min(0, x, -y))  for Or(y = 0, y < 0)
|                                                                             
|           Max(-1, x - 1)   Max(-1, x - 1, Min(x, -y))                       
|         - -------------- + --------------------------                for y > 0
|               1 - y                  1 - y                                  
<                                                                             
|         Max(-1, x - 1)   Max(-1, x - 1, Min(0, x, -y))                      
|       - -------------- + -----------------------------               for y >= 0  
|             1 - y                    1 - y                                  
|                                                                             
|   Max(-1, x - 1, -y - 1)   Max(-1, x - 1, -y - 1, Min(0, x))                
| - ---------------------- + ---------------------------------         otherwise
\           y + 1                          y + 1                     
```         

