# 28358: integrate(log(x+1)/(x*(x+1)))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28358](https://github.com/sympy/sympy/issues/28358) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2025-08-29 |
| **Updated** | 2026-06-04 |

## Body

```python
In [55]: e = log(x+1)/(x*(x+1))

In [56]: e
Out[56]: 
log(x + 1)
──────────
x⋅(x + 1) 

In [57]: integrate(e)
Out[57]: 
⌠              
⎮ log(x + 1)   
⎮ ────────── dx
⎮ x⋅(x + 1)    
⌡              

In [58]: 
```

Wolfram Alpha:

<img width="1040" height="197" alt="Image" src="https://github.com/user-attachments/assets/3651a81d-29b8-4a17-ae40-8920237db78c" />

---

This could be solved if partial fraction is applied to the expression:

```python
In [62]: e1 = log(x+1)/x

In [63]: e2 = -log(x+1)/(x+1)

In [64]: e1+e2
Out[64]: 
  log(x + 1)   log(x + 1)
- ────────── + ──────────
    x + 1          x     

In [65]: simplify(e1+e2)
Out[65]: 
log(x + 1)
──────────
x⋅(x + 1) 
```

```python
In [67]: integrate(e1+e2)
Out[67]: 
  ⎛⎧                                 2                                                      ⎞              
  ⎜⎪                              log (x + 1)                                               ⎟              
  ⎜⎪                              ───────────                                for │x + 1│ < 1⎟              
  ⎜⎪                                   2                                                    ⎟              
  ⎜⎪                                                                                        ⎟              
  ⎜⎪                                 2⎛  1  ⎞                                               ⎟              
  ⎜⎪                              log ⎜─────⎟                                               ⎟      ⎛   ⅈ⋅π⎞
- ⎜⎨                                  ⎝x + 1⎠                                       1       ⎟ - Li₂⎝x⋅ℯ   ⎠
  ⎜⎪                              ───────────                                for ─────── < 1⎟              
  ⎜⎪                                   2                                         │x + 1│    ⎟              
  ⎜⎪                                                                                        ⎟              
  ⎜⎪╭─╮3, 0 ⎛         1, 1, 1 │      ⎞   ╭─╮0, 3 ⎛1, 1, 1          │      ⎞                 ⎟              
  ⎜⎪│╶┐     ⎜                 │ x + 1⎟ + │╶┐     ⎜                 │ x + 1⎟     otherwise   ⎟              
  ⎜⎪╰─╯3, 3 ⎝0, 0, 0          │      ⎠   ╰─╯3, 3 ⎝         0, 0, 0 │      ⎠                 ⎟              
  ⎝⎩                                                                                        ⎠              

In [68]: 
```

```python
In [69]: integrate(e1)
Out[69]: 
    ⎛   ⅈ⋅π⎞
-Li₂⎝x⋅ℯ   ⎠

In [70]: integrate(e2)
Out[70]: 
    2        
-log (x + 1) 
─────────────
      2      

In [71]: 
```
