# 4379: integrate(1/((a-x)*(b-x)), x) is giving too complex results (probably correct)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4379](https://github.com/sympy/sympy/issues/4379) |
| **State** | open |
| **Labels** | `Bug`, `Performance`, `imported`, `integrals`, `polys` |
| **Opened** | 2009-01-31 |
| **Updated** | 2021-09-09 |

## Body

bc.. sage: var("x a b c")
(x, a, b, c)
sage: integrate(1/(a-x), x)
-log(a - x)
sage: integrate(1/((a-x)_(b-x)), x)
log(x - b)/(b - a) - log(x - a)/(b - a)
sage: integrate(1/((a-x)_(b-x)_(c-x)), x)
-log(x - c)/(c^2 + (-b - a)_c + a_b) + log(x - b)/((b - a)_c - b^2 + a_b) -
log(x - a)/((b - a)_c - a*b + a^2)

In [1]: var("a b c")
Out[1]: (a, b, c)

In [2]: integrate(1/(a-x), x)
Out[2]: -log(a - x)

In [3]: integrate(1/((a-x)*(b-x)), x)
Out[3]: 
⎛                    ⎛           ⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎞⎞  
⎜                    ⎜          ╱           2    2 ⎟⎟  
⎜                    ⎜a   b   ╲╱  -2⋅a⋅b + a  + b  ⎟⎟    ⎛               ⎽⎽⎽⎽⎽
⎜                  2⋅⎜─ + ─ + ─────────────────────⎟⎟    ⎜              ╱  
⎜     a + b          ⎝2   2             2          ⎠⎟    ⎜    a   b   ╲╱  -2⋅a
⎜─────────────── - ─────────────────────────────────⎟⋅log⎜x - ─ - ─ - ────────
⎜         2    2                     2    2         ⎟    ⎝    2   2  
⎝2⋅a⋅b - a  - b             2⋅a⋅b - a  - b          ⎠                         

```
             ⎛                    ⎛           ⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎞⎞        
             ⎜                    ⎜          ╱           2    2 ⎟⎟        
```

⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎞   ⎜                    ⎜a   b   ╲╱  -2⋅a⋅b + a  + b  ⎟⎟    ⎛  
      2    2 ⎟   ⎜                  2⋅⎜─ + ─ - ─────────────────────⎟⎟    ⎜  
⋅b + a  + b  ⎟   ⎜     a + b          ⎝2   2             2          ⎠⎟    ⎜  
─────────────⎟ + ⎜─────────────── - ─────────────────────────────────⎟⋅log⎜x -
  2          ⎠   ⎜         2    2                     2    2         ⎟    ⎝  
                 ⎝2⋅a⋅b - a  - b             2⋅a⋅b - a  - b          ⎠        

```
        ⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎽⎞
       ╱           2    2 ⎟
```

 a   b   ╲╱  -2⋅a⋅b + a  + b  ⎟
 ─ - ─ + ─────────────────────⎟
 2   2             2          ⎠

In [4]: integrate(1/((a-x)_(b-x)_(c-x)), x)
[hangs]

p. Original issue for "#4379":https://github.com/sympy/sympy/issues/4379: "http://code.google.com/p/sympy/issues/detail?id=1280":http://code.google.com/p/sympy/issues/detail?id=1280

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

p. Referenced issues: "#6067":https://github.com/sympy/sympy/issues/6067

p. Original owner: "https://code.google.com/u/101069955704897915480/":https://code.google.com/u/101069955704897915480/

