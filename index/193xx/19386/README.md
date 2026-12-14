# 19386: Factor only some terms of an Add using connected components

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19386](https://github.com/sympy/sympy/issues/19386) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-05-20 |
| **Updated** | 2020-05-23 |

## Body

I keep seeing the same problem come up that I want to "factor" something that has an extra term e.g.:
```julia
In [130]: e = expand((x+y)**3 + z)                                                                                                

In [131]: e                                                                                                                       
Out[131]: 
 3      2          2    3    
x  + 3⋅x ⋅y + 3⋅x⋅y  + y  + z

In [132]: factor(e)                                                                                                               
Out[132]: 
 3      2          2    3    
x  + 3⋅x ⋅y + 3⋅x⋅y  + y  + z
```
The `z`-term is preventing factoring so if we temporarily remove it then factoring becomes possible:
```
In [133]: factor(e-z) + z                                                                                                         
Out[133]: 
           3
z + (x + y) 
```
In general it would be nice if there was a way to infer which terms of an Add could be factored together and factor those. I've made a quick function using connected components that does this. Terms are grouped together based on having symbols in common. Then the separate groups are factored:
```python
from sympy.utilities.iterables import connected_components

def factor_components(expr):
    assert isinstance(expr, Add)

    V = expr.args
    E = []
    for n1, t1 in enumerate(V):
        for t2 in V[:n1]:
            if t1.free_symbols & t2.free_symbols:
                E.append((t1, t2))

    components = connected_components((V, E))

    return Add(*(factor(Add(*c)) for c in components))
```
With that we have:
```julia
In [134]: factor_components(e)                                                                                                    
Out[134]: 
           3
z + (x + y) 
```
The`factor_components` function seems to work well where you want to factor subterms that all have symbols so that there is no constant term. When there is a constant term it is not clear which component it should be factored with.

A contrived bigger example:
```julia
In [144]: e = expand((x+y)**10 + z*(t+1)**20)                                                                                     

In [145]: e                                                                                                                       
Out[145]: 
 20         19          18           17           16            15            14            13             12             11    
t  ⋅z + 20⋅t  ⋅z + 190⋅t  ⋅z + 1140⋅t  ⋅z + 4845⋅t  ⋅z + 15504⋅t  ⋅z + 38760⋅t  ⋅z + 77520⋅t  ⋅z + 125970⋅t  ⋅z + 167960⋅t  ⋅z +

         10             9             8            7            6            5           4           3          2               
 184756⋅t  ⋅z + 167960⋅t ⋅z + 125970⋅t ⋅z + 77520⋅t ⋅z + 38760⋅t ⋅z + 15504⋅t ⋅z + 4845⋅t ⋅z + 1140⋅t ⋅z + 190⋅t ⋅z + 20⋅t⋅z + x

10       9         8  2        7  3        6  4        5  5        4  6        3  7       2  8         9    10    
   + 10⋅x ⋅y + 45⋅x ⋅y  + 120⋅x ⋅y  + 210⋅x ⋅y  + 252⋅x ⋅y  + 210⋅x ⋅y  + 120⋅x ⋅y  + 45⋅x ⋅y  + 10⋅x⋅y  + y   + z

In [146]: factor(e)                                                                                                               
Out[146]: 
 20         19          18           17           16            15            14            13             12             11    
t  ⋅z + 20⋅t  ⋅z + 190⋅t  ⋅z + 1140⋅t  ⋅z + 4845⋅t  ⋅z + 15504⋅t  ⋅z + 38760⋅t  ⋅z + 77520⋅t  ⋅z + 125970⋅t  ⋅z + 167960⋅t  ⋅z +

         10             9             8            7            6            5           4           3          2               
 184756⋅t  ⋅z + 167960⋅t ⋅z + 125970⋅t ⋅z + 77520⋅t ⋅z + 38760⋅t ⋅z + 15504⋅t ⋅z + 4845⋅t ⋅z + 1140⋅t ⋅z + 190⋅t ⋅z + 20⋅t⋅z + x

10       9         8  2        7  3        6  4        5  5        4  6        3  7       2  8         9    10    
   + 10⋅x ⋅y + 45⋅x ⋅y  + 120⋅x ⋅y  + 210⋅x ⋅y  + 252⋅x ⋅y  + 210⋅x ⋅y  + 120⋅x ⋅y  + 45⋅x ⋅y  + 10⋅x⋅y  + y   + z

In [147]: factor_components(e)                                                                                                    
Out[147]: 
         20          10
z⋅(t + 1)   + (x + y)  
```
Most often when I see this issue coming up there is just a single additional term preventing factorisation.
