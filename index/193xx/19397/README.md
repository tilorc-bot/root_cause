# 19397: Simplify complicated expressions with common subexpressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19397](https://github.com/sympy/sympy/issues/19397) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-05-22 |
| **Updated** | 2020-05-23 |

## Body

Often large and complicated expressions arise from having repeated subexpressions. This happens very often when using the eigenvectors and eigenvalues of a symbolic matrix as is the case in `dsolve` for systems: https://github.com/sympy/sympy/pull/19341#issuecomment-632590103

Here's an example using a quartic:
```julia
In [8]: r1,r2,r3,r4 = roots(x**4 + x**3 + x**2 + x + 2)                                                                           

In [9]: r1                                                                                                                        
Out[9]: 
                  ______________________________________________________________________________________________________________
                 ╱             _________________                                                                                
                ╱    5        ╱    35   √1047⋅ⅈ                                     5                                           
               ╱   - ─ - 2⋅3 ╱  - ─── + ───────  + ──────────────────────────────────────────────────────────────────── - ──────
              ╱      6     ╲╱     216      72                __________________________________________________________         
             ╱                                              ╱                                        _________________         ╱
            ╱                                              ╱    5               11                  ╱    35   √1047⋅ⅈ     9⋅3 ╱ 
           ╱                                       4⋅     ╱   - ── + ─────────────────────── + 2⋅3 ╱  - ─── + ───────       ╲╱  
          ╱                                              ╱      12         _________________     ╲╱     216      72             
         ╱                                              ╱                 ╱    35   √1047⋅ⅈ                                     
        ╱                                              ╱             9⋅3 ╱  - ─── + ───────                                     
  1   ╲╱                                             ╲╱                ╲╱     216      72                                       
- ─ + ──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
  4                                                                        2                                                    

__________________                                                                     
                                                                                       
     11                                                                                
─────────────────                                                                      
_________________            __________________________________________________________
    35   √1047⋅ⅈ            ╱                                        _________________ 
 - ─── + ───────           ╱    5               11                  ╱    35   √1047⋅ⅈ  
   216      72            ╱   - ── + ─────────────────────── + 2⋅3 ╱  - ─── + ───────  
                         ╱      12         _________________     ╲╱     216      72    
                        ╱                 ╱    35   √1047⋅ⅈ                            
                       ╱             9⋅3 ╱  - ─── + ───────                            
                     ╲╱                ╲╱     216      72                              
────────────────── - ──────────────────────────────────────────────────────────────────
                                                     2                                 

In [10]: list(r1.atoms(Pow))[-1]                                                                                                  
Out[10]: 
    _________________
   ╱    35   √1047⋅ⅈ 
3 ╱  - ─── + ─────── 
╲╱     216      72   

In [11]: f = list(r1.atoms(Pow))[-1]                                                                                              

In [12]: fs = Symbol('f')                                                                                                         

In [13]: r1p = Subs(r1.subs(f, fs), fs, f)                                                                                        

In [14]: r1p                                                                                                                      
Out[14]: 
⎛                                _________________________________________    ⎞│                       
⎜                               ╱        5             5               11     ⎟│                       
⎜                              ╱  -2⋅f - ─ + ────────────────────── - ───     ⎟│                       
⎜      ________________       ╱          6         ________________   9⋅f     ⎟│                       
⎜     ╱       5     11       ╱                    ╱       5     11            ⎟│                       
⎜    ╱  2⋅f - ── + ───      ╱                4⋅  ╱  2⋅f - ── + ───            ⎟│                       
⎜  ╲╱         12   9⋅f    ╲╱                   ╲╱         12   9⋅f           1⎟│      _________________
⎜- ──────────────────── + ──────────────────────────────────────────────── - ─⎟│     ╱    35   √1047⋅ⅈ 
⎝           2                                    2                           4⎠│f=3 ╱  - ─── + ─────── 
                                                                                  ╲╱     216      72   

In [15]: r1.count_ops()                                                                                                           
Out[15]: 80

In [16]: r1p.count_ops()                                                                                                          
Out[16]: 40

In [17]: r1p.doit() == r1                                                                                                         
Out[17]: True
```
In fact we can go further:
```julia
In [61]: g = list(r1p.atoms(Pow))[-2].args[0]                                                                                     

In [62]: gs = Symbol('g')                                                                                                         

In [63]: g                                                                                                                        
Out[63]: 
      5     11
2⋅f - ── + ───
      12   9⋅f

In [64]: shift= S(5)/12 - 11/(9*fs)                                                                                               

In [65]: r1p2 = Subs(Subs(r1.subs(f, fs).subs(g + shift, gs+shift), gs, g), fs, f)                                                

In [66]: r1p2                                                                                                                     
Out[66]: 
⎛           _______________    ⎞│                                         
⎜          ╱      5    5       ⎟│                                         
⎜         ╱  -g - ─ + ────     ⎟│                                         
⎜  √g   ╲╱        4   4⋅√g    1⎟│                        _________________
⎜- ── + ─────────────────── - ─⎟│        5     11       ╱    35   √1047⋅ⅈ 
⎝  2             2            4⎠│g=2⋅f - ── + ───, f=3 ╱  - ─── + ─────── 
                                         12   9⋅f    ╲╱     216      72   

In [67]: r1p2.count_ops()                                                                                                         
Out[67]: 30

In [68]: r1p2.doit() == r1                                                                                                        
Out[68]: True
```
A similar thing happens when computing eigenvectors in that the potentially complicated expressions for the eigenvalues will appear in them:
For example:
```julia
In [19]: a, b, c, d = symbols('a:d')                                                                                              

In [20]: Matrix([[a, b], [c, d]]).eigenvects()                                                                                    
Out[20]: 
⎡⎛           _________________________     ⎡⎡               -2⋅b                 ⎤⎤⎞  ⎛           _________________________     
⎢⎜          ╱  2                    2      ⎢⎢────────────────────────────────────⎥⎥⎟  ⎜          ╱  2                    2      
⎢⎜a   d   ╲╱  a  - 2⋅a⋅d + 4⋅b⋅c + d       ⎢⎢           _________________________⎥⎥⎟  ⎜a   d   ╲╱  a  - 2⋅a⋅d + 4⋅b⋅c + d       
⎢⎜─ + ─ - ────────────────────────────, 1, ⎢⎢          ╱  2                    2 ⎥⎥⎟, ⎜─ + ─ + ────────────────────────────, 1, 
⎢⎜2   2                2                   ⎢⎢a - d + ╲╱  a  - 2⋅a⋅d + 4⋅b⋅c + d  ⎥⎥⎟  ⎜2   2                2                   
⎢⎜                                         ⎢⎢                                    ⎥⎥⎟  ⎜                                         
⎣⎝                                         ⎣⎣                 1                  ⎦⎦⎠  ⎝                                         

⎡⎡               -2⋅b                 ⎤⎤⎞⎤
⎢⎢────────────────────────────────────⎥⎥⎟⎥
⎢⎢           _________________________⎥⎥⎟⎥
⎢⎢          ╱  2                    2 ⎥⎥⎟⎥
⎢⎢a - d - ╲╱  a  - 2⋅a⋅d + 4⋅b⋅c + d  ⎥⎥⎟⎥
⎢⎢                                    ⎥⎥⎟⎥
⎣⎣                 1                  ⎦⎦⎠⎦
```

1. Maybe there should be an option to get expressions for the roots of a polynomial as a Subs. It is well known that the quadratic, cubic and quartic formulas can be written more succinctly using intermediate variables:
https://en.wikipedia.org/wiki/Quartic_function#General_formula_for_roots

2. Also maybe there should be an option to get the eigenvectors of a matrix in a form where the eigenvalues or some particular part of them is factored out of the larger expression. When the eigenvectors are complicated it is usually because their expressions contain the complicated formula for the eigenvalues.

3. It would also be useful to have a function called something like `csesimp` that can find common subexpressions and rewrite as a `Subs` using some sort of simplification heuristic rather than completely reducing in the way that `cse` does. It should be able to do something like the simplification of `r1` shown above.
