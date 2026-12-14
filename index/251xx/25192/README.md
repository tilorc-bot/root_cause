# 25192: roots_binomial should use exponentials instead of trig

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25192](https://github.com/sympy/sympy/issues/25192) |
| **State** | open |
| **Labels** | `polys`, `solvers`, `solvers.nonlinsolve` |
| **Opened** | 2023-05-30 |
| **Updated** | 2023-05-31 |

## Body

While investigating gh-21907 I realised that the cause of the problem there is that roots returns complicated trig expressions:
```python
In [2]: roots(x**7 + 1, x)
Out[2]: 
⎧   ⎛π⎞        ⎛π⎞          2⎛π⎞      2⎛π⎞          2⎛π⎞      2⎛π⎞          ⎛π⎞    ⎛π⎞          ⎛π⎞
⎨cos⎜─⎟ + ⅈ⋅sin⎜─⎟: 1, - cos ⎜─⎟ - sin ⎜─⎟: 1, - cos ⎜─⎟ + sin ⎜─⎟ - 2⋅ⅈ⋅sin⎜─⎟⋅cos⎜─⎟: 1, - sin⎜─⎟
⎩   ⎝7⎠        ⎝7⎠           ⎝7⎠       ⎝7⎠           ⎝7⎠       ⎝7⎠          ⎝7⎠    ⎝7⎠          ⎝7⎠

    ⎛2⋅π⎞      ⎛π⎞    ⎛2⋅π⎞        ⎛π⎞    ⎛2⋅π⎞        ⎛2⋅π⎞    ⎛π⎞        ⎛π⎞    ⎛2⋅π⎞      ⎛π⎞   
⋅sin⎜───⎟ + cos⎜─⎟⋅cos⎜───⎟ + ⅈ⋅sin⎜─⎟⋅cos⎜───⎟ + ⅈ⋅sin⎜───⎟⋅cos⎜─⎟: 1, sin⎜─⎟⋅sin⎜───⎟ + cos⎜─⎟⋅co
    ⎝ 7 ⎠      ⎝7⎠    ⎝ 7 ⎠        ⎝7⎠    ⎝ 7 ⎠        ⎝ 7 ⎠    ⎝7⎠        ⎝7⎠    ⎝ 7 ⎠      ⎝7⎠   

 ⎛2⋅π⎞        ⎛2⋅π⎞    ⎛π⎞        ⎛π⎞    ⎛2⋅π⎞          ⎛π⎞    ⎛3⋅π⎞      ⎛π⎞    ⎛3⋅π⎞        ⎛π⎞  
s⎜───⎟ - ⅈ⋅sin⎜───⎟⋅cos⎜─⎟ + ⅈ⋅sin⎜─⎟⋅cos⎜───⎟: 1, - sin⎜─⎟⋅sin⎜───⎟ - cos⎜─⎟⋅cos⎜───⎟ - ⅈ⋅sin⎜─⎟⋅c
 ⎝ 7 ⎠        ⎝ 7 ⎠    ⎝7⎠        ⎝7⎠    ⎝ 7 ⎠          ⎝7⎠    ⎝ 7 ⎠      ⎝7⎠    ⎝ 7 ⎠        ⎝7⎠  

  ⎛3⋅π⎞        ⎛3⋅π⎞    ⎛π⎞          ⎛π⎞    ⎛3⋅π⎞      ⎛π⎞    ⎛3⋅π⎞        ⎛3⋅π⎞    ⎛π⎞        ⎛π⎞ 
os⎜───⎟ + ⅈ⋅sin⎜───⎟⋅cos⎜─⎟: 1, - cos⎜─⎟⋅cos⎜───⎟ + sin⎜─⎟⋅sin⎜───⎟ - ⅈ⋅sin⎜───⎟⋅cos⎜─⎟ - ⅈ⋅sin⎜─⎟⋅
  ⎝ 7 ⎠        ⎝ 7 ⎠    ⎝7⎠          ⎝7⎠    ⎝ 7 ⎠      ⎝7⎠    ⎝ 7 ⎠        ⎝ 7 ⎠    ⎝7⎠        ⎝7⎠ 

   ⎛3⋅π⎞   ⎫
cos⎜───⎟: 1⎬
   ⎝ 7 ⎠   ⎭
```
Those cause a big slowdown in solve_poly_system because it substitutes the roots from one polynomial and then attempts further manipulation. These trig functions come from the call to expand here:
https://github.com/sympy/sympy/blob/821bf9133c61f208bbd8ae1237acba40d83b3401/sympy/polys/polyroots.py#L383-L384
I have previously found that this call to expand causes problems such as big slowdowns in other operations.

I think it would be better if roots used exponentials rather than trig here. I am preparing a PR that does this but thought I would open an issue where anyone could discuss what they think about such a change. Here is what my branch currently gives:
```python
In [1]: roots(x**7 + 1, x)
Out[1]: 
⎧        -5⋅ⅈ⋅π       -3⋅ⅈ⋅π       -ⅈ⋅π       ⅈ⋅π      3⋅ⅈ⋅π      5⋅ⅈ⋅π   ⎫
⎪        ───────      ───────      ─────      ───      ─────      ─────   ⎪
⎨           7            7           7         7         7          7     ⎬
⎪-1: 1, ℯ       : 1, ℯ       : 1, ℯ     : 1, ℯ   : 1, ℯ     : 1, ℯ     : 1⎪
⎩                                                                         ⎭
```
This change causes some test failures because the exact output of some things changes but I think that it is better and those tests should be changed. In general exponentials are much nicer than trig functions and are better suited to symbolic manipulation because they have a nice multiplicative rule e.g.:
```python
In [2]: prod(roots(x**7 + 1, x))
Out[2]: -1
```
(On master that gives a messy trig expression.)

It is also better if the different expressions for the roots can share symbolic expressions so it is useful that they can all have the same leading factor but different roots of unity. That makes simplifications like the `prod` example above trivial.

With this change to roots the issue gh-21907 is solved and the solutions can be computed in reasonable time:
```python
In [5]: %time nonlinsolve([6*x*(4*x**2 + y**6),18*y**2*(x**2*y**3 - 1)], x, y)
CPU times: user 241 ms, sys: 0 ns, total: 241 ms
Wall time: 239 ms
Out[5]: 
⎧        ⎛                   -7⋅ⅈ⋅π ⎞  ⎛                   -ⅈ⋅π ⎞  ⎛                   5⋅ⅈ⋅π⎞  ⎛   
⎪        ⎜ 6 ____            ───────⎟  ⎜ 6 ____            ─────⎟  ⎜ 6 ____            ─────⎟  ⎜6 _
⎨        ⎜-╲╱ -2 ⋅√2    2/9     9   ⎟  ⎜-╲╱ -2 ⋅√2    2/9    9  ⎟  ⎜-╲╱ -2 ⋅√2    2/9    9  ⎟  ⎜╲╱ 
⎪(0, 0), ⎜───────────, 2   ⋅ℯ       ⎟, ⎜───────────, 2   ⋅ℯ     ⎟, ⎜───────────, 2   ⋅ℯ     ⎟, ⎜───
⎩        ⎝     2                    ⎠  ⎝     2                  ⎠  ⎝     2                  ⎠  ⎝   

              -7⋅ⅈ⋅π ⎞  ⎛                 -ⅈ⋅π ⎞  ⎛                 5⋅ⅈ⋅π⎞  ⎛         __________   
___           ───────⎟  ⎜6 ____           ─────⎟  ⎜6 ____           ─────⎟  ⎜  2/3   ╱      2/3    
-2 ⋅√2   2/9     9   ⎟  ⎜╲╱ -2 ⋅√2   2/9    9  ⎟  ⎜╲╱ -2 ⋅√2   2/9    9  ⎟  ⎜-2   ⋅╲╱  -(-1)       
──────, 2   ⋅ℯ       ⎟, ⎜─────────, 2   ⋅ℯ     ⎟, ⎜─────────, 2   ⋅ℯ     ⎟, ⎜────────────────────, 
 2                   ⎠  ⎝    2                 ⎠  ⎝    2                 ⎠  ⎝         2            

      -5⋅ⅈ⋅π ⎞  ⎛         __________         ⅈ⋅π⎞  ⎛         __________         7⋅ⅈ⋅π⎞  ⎛        __
      ───────⎟  ⎜  2/3   ╱      2/3          ───⎟  ⎜  2/3   ╱      2/3          ─────⎟  ⎜ 2/3   ╱  
 2/9     9   ⎟  ⎜-2   ⋅╲╱  -(-1)        2/9   9 ⎟  ⎜-2   ⋅╲╱  -(-1)        2/9    9  ⎟  ⎜2   ⋅╲╱  -
2   ⋅ℯ       ⎟, ⎜────────────────────, 2   ⋅ℯ   ⎟, ⎜────────────────────, 2   ⋅ℯ     ⎟, ⎜──────────
             ⎠  ⎝         2                     ⎠  ⎝         2                       ⎠  ⎝        2 

________        -5⋅ⅈ⋅π ⎞  ⎛        __________        ⅈ⋅π⎞  ⎛        __________        7⋅ⅈ⋅π⎞       
    2/3         ───────⎟  ⎜ 2/3   ╱      2/3         ───⎟  ⎜ 2/3   ╱      2/3         ─────⎟  ⎛ 6 _
(-1)       2/9     9   ⎟  ⎜2   ⋅╲╱  -(-1)       2/9   9 ⎟  ⎜2   ⋅╲╱  -(-1)       2/9    9  ⎟  ⎜-╲╱ 
────────, 2   ⋅ℯ       ⎟, ⎜──────────────────, 2   ⋅ℯ   ⎟, ⎜──────────────────, 2   ⋅ℯ     ⎟, ⎜────
                       ⎠  ⎝        2                    ⎠  ⎝        2                      ⎠  ⎝    

                             ⎛                               -ⅈ⋅π ⎞  ⎛                             
__ 3 ___     2/3          ⎞  ⎜ 6 ___ 3 ___     2/3           ─────⎟  ⎜ 6 ___ 3 ___     2/3         
2 ⋅╲╱ 2 ⋅√2⋅2   ⋅ⅈ     2/9⎟  ⎜-╲╱ 2 ⋅╲╱ 2 ⋅√2⋅2   ⋅ⅈ    2/9    3  ⎟  ⎜-╲╱ 2 ⋅╲╱ 2 ⋅√2⋅2   ⋅ⅈ    2/9
───────────────────, -2   ⎟, ⎜───────────────────────, 2   ⋅ℯ     ⎟, ⎜───────────────────────, 2   
       4                  ⎠  ⎝           4                        ⎠  ⎝           4                 

  ⅈ⋅π⎞                                  ⎛                             -ⅈ⋅π ⎞  ⎛                    
  ───⎟  ⎛6 ___ 3 ___     2/3         ⎞  ⎜6 ___ 3 ___     2/3          ─────⎟  ⎜6 ___ 3 ___     2/3 
   3 ⎟  ⎜╲╱ 2 ⋅╲╱ 2 ⋅√2⋅2   ⋅ⅈ    2/9⎟  ⎜╲╱ 2 ⋅╲╱ 2 ⋅√2⋅2   ⋅ⅈ   2/9    3  ⎟  ⎜╲╱ 2 ⋅╲╱ 2 ⋅√2⋅2   ⋅
⋅ℯ   ⎟, ⎜─────────────────────, -2   ⎟, ⎜─────────────────────, 2   ⋅ℯ     ⎟, ⎜────────────────────
     ⎠  ⎝          4                 ⎠  ⎝          4                       ⎠  ⎝          4         

         ⅈ⋅π⎞⎫
         ───⎟⎪
ⅈ   2/9   3 ⎟⎬
─, 2   ⋅ℯ   ⎟⎪
            ⎠⎭
```
There are other ways that this output from nonlinsolve can be improved but I think the fact that this goes from something that hangs to something that is computed in a fraction of a second shows that the current trig output is not good.

Another issue with `roots_binomial` is that it returns expressions involving roots with minus signs insice e.g.:
```python
In [1]: roots(x**3 + y**2, x)
Out[1]: 
⎧                  _____           _____          _____           _____   ⎫
⎪   _____       3 ╱   2         3 ╱   2        3 ╱   2         3 ╱   2    ⎪
⎨3 ╱   2        ╲╱  -y     √3⋅ⅈ⋅╲╱  -y         ╲╱  -y     √3⋅ⅈ⋅╲╱  -y     ⎬
⎪╲╱  -y  : 1, - ──────── - ─────────────: 1, - ──────── + ─────────────: 1⎪
⎩                  2             2                2             2         ⎭
```
There is no need to introduce expressions like `cbrt(-y**2)` here since we can use `cbrt(y**2)` and allow the roots of unity to absorb the difference. My branch gives:
```python
In [1]: roots(x**3 + y**2, x)
Out[1]: 
⎧         -ⅈ⋅π               ⅈ⋅π                ⎫
⎪   ____  ─────        ____  ───         ____   ⎪
⎨3 ╱  2     3       3 ╱  2    3       3 ╱  2    ⎬
⎪╲╱  y  ⋅ℯ     : 1, ╲╱  y  ⋅ℯ   : 1, -╲╱  y  : 1⎪
⎩                                               ⎭
```
These expressions are not individually equivalent but as a set of three expressions they represent the same set of roots for all values of the symbolic parameter y.
