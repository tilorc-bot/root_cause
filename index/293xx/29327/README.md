# 29327: manualintegrate: improper handling of Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29327](https://github.com/sympy/sympy/issues/29327) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-03-05 |
| **Updated** | 2026-03-11 |

## Body

Hi everyone, I wanted to open a discussion on the management of `Piecewise` expressions in `manualintegrate`. While I was trying to review an old PR on integrals, I noticed that `Piecewise` expressions are often handled poorly, generating useless output. This usually happens when we have the same symbol in the denominator. Among some cases I found, for example:
```python
In [43]: f = 1/(4*a*x + 4*a)
Out[44]: 
⎧log(4⋅a⋅x + 4⋅a)           
⎪────────────────  for a ≠ 0
⎨      4⋅a                  
⎪                           
⎩     zoo⋅x        otherwise
```
This seems to be a problem in `substitution_rule` (I just took a quick look).
I then noticed that I didn't handle the same problem in `sqrt_fractional_linear_rule`:
```python
In [2]: f= sqrt(1/(a*x + a))
Out[3]: 
⎧       2                  
⎪───────────────  for a ≠ 0
⎪      _________           
⎪     ╱    1               
⎪a⋅  ╱  ───────            
⎨  ╲╱   a⋅x + a            
⎪                          
⎪         ___              
⎪        ╱ 1               
⎪   x⋅  ╱  ─      otherwise
⎩     ╲╱   a  
```
This is another example with a different cause:
```python3
In [45]: f = 1/(a**4*x**2 + a**2)
Out[46]: 
⎧    ⎛    x    ⎞            
⎪atan⎜─────────⎟            
⎪    ⎜     ____⎟            
⎪    ⎜    ╱ 1  ⎟            
⎪    ⎜   ╱  ── ⎟            
⎪    ⎜  ╱    2 ⎟            
⎪    ⎝╲╱    a  ⎠       2    
⎪───────────────  for a  ≠ 0
⎪         ____              
⎨  4     ╱ 1                
⎪ a ⋅   ╱  ──               
⎪      ╱    2               
⎪    ╲╱    a                
⎪                           
⎪     -1                    
⎪     ────        otherwise 
⎪      4                    
⎪     a ⋅x                  
⎩          
```
All these things combined can lead to a very long and unreadable output, for example:
```python3
In [47]:  f = sqrt((a - x)/(a + x))/x
In [48]: integrate(f, x, manual=True)
Out[48]: 
⎧   ⎛  ⎛    _______    ⎞⎞      ⎛  ⎛    _______    ⎞⎞         ⎛    _______⎞           
⎪   ⎜  ⎜   ╱ a - x     ⎟⎟      ⎜  ⎜   ╱ a - x     ⎟⎟         ⎜   ╱ a - x ⎟           
⎪log⎜a⋅⎜  ╱  ─────  - 1⎟⎟ - log⎜a⋅⎜  ╱  ─────  + 1⎟⎟ + 2⋅atan⎜  ╱  ───── ⎟  for a ≠ 0
⎨   ⎝  ⎝╲╱   a + x     ⎠⎠      ⎝  ⎝╲╱   a + x     ⎠⎠         ⎝╲╱   a + x ⎠           
⎪                                                                                    
⎪                                ⅈ⋅log(x)                                   otherwise
⎩ 
```
Becomes:
```python3
In [5]: integrate(f, x, manual=True)
Out[5]: 
⎧     ⎛                                                                                        ⎛⎧     ↪
⎪     ⎜  ⎛⎧             _______                 ⎞   ⎛⎧             _______                 ⎞   ⎜⎪     ↪
⎪     ⎜  ⎜⎪            ╱ a - x                  ⎟   ⎜⎪            ╱ a - x                  ⎟   ⎜⎪atan ↪
⎪     ⎜  ⎜⎪     zoo⋅  ╱  ─────         for a = 0⎟   ⎜⎪     zoo⋅  ╱  ─────         for a = 0⎟   ⎜⎪     ↪
⎪     ⎜  ⎜⎪         ╲╱   a + x                  ⎟   ⎜⎪         ╲╱   a + x                  ⎟   ⎜⎪──── ↪
⎪     ⎜  ⎜⎪                                     ⎟   ⎜⎪                                     ⎟   ⎜⎪     ↪
⎪-4⋅a⋅⎜- ⎜⎨   ⎛        _______      ⎞           ⎟ + ⎜⎨   ⎛        _______      ⎞           ⎟ - ⎜⎨     ↪
⎨     ⎜  ⎜⎪   ⎜       ╱ a - x       ⎟           ⎟   ⎜⎪   ⎜       ╱ a - x       ⎟           ⎟   ⎜⎪     ↪
⎪     ⎜  ⎜⎪log⎜4⋅a⋅  ╱  ─────  - 4⋅a⎟           ⎟   ⎜⎪log⎜4⋅a⋅  ╱  ─────  + 4⋅a⎟           ⎟   ⎜⎪ ─── ↪
⎪     ⎜  ⎜⎪   ⎝    ╲╱   a + x       ⎠           ⎟   ⎜⎪   ⎝    ╲╱   a + x       ⎠           ⎟   ⎜⎪     ↪
⎪     ⎜  ⎜⎪──────────────────────────  otherwise⎟   ⎜⎪──────────────────────────  otherwise⎟   ⎜⎪     ↪
⎪     ⎜  ⎝⎩           4⋅a                       ⎠   ⎝⎩           4⋅a                       ⎠   ⎜⎪ 2⋅a ↪
⎪     ⎝                                                                                        ⎝⎩     ↪
⎪                                                                                                     ↪
⎩                                                           ⅈ⋅log(x)                                  ↪

↪ ⎛    _______⎞           ⎞⎞           
↪ ⎜   ╱ a - x ⎟           ⎟⎟           
↪ ⎜  ╱  ───── ⎟           ⎟⎟           
↪ ⎝╲╱   a + x ⎠           ⎟⎟           
↪ ─────────────  for a ≠ 0⎟⎟           
↪    2⋅a                  ⎟⎟           
↪                         ⎟⎟  for a ≠ 0
↪    -1                   ⎟⎟           
↪ ────────────   otherwise⎟⎟           
↪      _______            ⎟⎟           
↪     ╱ a - x             ⎟⎟           
↪ ⋅  ╱  ─────             ⎟⎟           
↪  ╲╱   a + x             ⎠⎠           
↪                                      
↪                             otherwise
```
I think it would be good to report here all the integrals handled poorly. 
Another incorrect example I found is this one, where Piecewise should be created while it is not:
```python3
In [2]: f = x*atan(a*x)

In [3]: integrate(f, x, manual=True)
Out[3]: 
    ⎛         ⎛    x    ⎞⎞               
    ⎜     atan⎜─────────⎟⎟               
    ⎜         ⎜     ____⎟⎟               
    ⎜         ⎜    ╱ 1  ⎟⎟               
    ⎜         ⎜   ╱  ── ⎟⎟               
    ⎜         ⎜  ╱    2 ⎟⎟               
    ⎜x        ⎝╲╱    a  ⎠⎟               
  a⋅⎜── - ───────────────⎟               
    ⎜ 2            ____  ⎟               
    ⎜a      4     ╱ 1    ⎟               
    ⎜      a ⋅   ╱  ──   ⎟               
    ⎜           ╱    2   ⎟    2          
    ⎝         ╲╱    a    ⎠   x ⋅atan(a⋅x)
- ──────────────────────── + ────────────
             2                    2    
```
it should look this way
```python3
In [5]: integrate(f, x)
Out[5]: 
⎧ 2                                       
⎪x ⋅atan(a⋅x)    x    atan(a⋅x)           
⎪──────────── - ─── + ─────────  for a ≠ 0
⎨     2         2⋅a        2              
⎪                       2⋅a               
⎪                                         
⎩              0                 otherwise
```
This example was taken from a test in `test_manual` and it's incorrect. It would also be interesting to open a discussion about tests, since many results are assumed to be true without any checks.

