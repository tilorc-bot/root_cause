# 14214: apart(1/(x**n + 1), x, full=True).doit()  causes an error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14214](https://github.com/sympy/sympy/issues/14214) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2018-02-15 |
| **Updated** | 2019-02-26 |

## Body

```
>>> n  = symbols('n', positive=True, integer=True)
>>> apart(1/(x**n + 1), x, full=True).doit()
Traceback (most recent call last):

  File "<ipython-input-35-8b6f4d6cfef1>", line 1, in <module>
    apart(1/(x**n + 1), x, full=True).doit()

  File ".\sympy\utilities\decorator.py", line 37, in threaded_func
    return func(expr, *args, **kwargs)

  File ".\sympy\polys\partfrac.py", line 86, in apart
    raise PolynomialError(msg)

PolynomialError: x**n contains an element of the generators set
```
Also, I think "contains an element of the generators set" is a typo
I think it should be "contains an element of the generating set" or "contains an element of the set of generators"

```
>>> apart(1/((x + a)*(x + b)), x)
       1                 1       
─────────────── - ───────────────
(a - b)⋅(b + x)   (a - b)⋅(a + x)
```
Should this be a piecewise thing, depending on whether or not a = b

```
>>> apart(1/(x**11 - 1), x, full=True).doit()
        ⎛5⋅π⎞        ⎛5⋅π⎞               ⎛5⋅π⎞        ⎛5⋅π⎞              ⎛4⋅π⎞
   - cos⎜───⎟ - ⅈ⋅sin⎜───⎟          - cos⎜───⎟ + ⅈ⋅sin⎜───⎟           cos⎜───⎟
        ⎝ 11⎠        ⎝ 11⎠               ⎝ 11⎠        ⎝ 11⎠              ⎝ 11⎠
────────────────────────────── + ────────────────────────────── + ────────────
   ⎛       ⎛5⋅π⎞        ⎛5⋅π⎞⎞      ⎛       ⎛5⋅π⎞        ⎛5⋅π⎞⎞      ⎛       ⎛
11⋅⎜x + cos⎜───⎟ + ⅈ⋅sin⎜───⎟⎟   11⋅⎜x + cos⎜───⎟ - ⅈ⋅sin⎜───⎟⎟   11⋅⎜x - cos⎜
   ⎝       ⎝ 11⎠        ⎝ 11⎠⎠      ⎝       ⎝ 11⎠        ⎝ 11⎠⎠      ⎝       ⎝

        ⎛4⋅π⎞               ⎛4⋅π⎞        ⎛4⋅π⎞                ⎛3⋅π⎞        ⎛3⋅
 - ⅈ⋅sin⎜───⎟            cos⎜───⎟ + ⅈ⋅sin⎜───⎟           - cos⎜───⎟ - ⅈ⋅sin⎜──
        ⎝ 11⎠               ⎝ 11⎠        ⎝ 11⎠                ⎝ 11⎠        ⎝ 1
────────────────── + ────────────────────────────── + ────────────────────────
4⋅π⎞        ⎛4⋅π⎞⎞      ⎛       ⎛4⋅π⎞        ⎛4⋅π⎞⎞      ⎛       ⎛3⋅π⎞        
───⎟ + ⅈ⋅sin⎜───⎟⎟   11⋅⎜x - cos⎜───⎟ - ⅈ⋅sin⎜───⎟⎟   11⋅⎜x + cos⎜───⎟ + ⅈ⋅sin
 11⎠        ⎝ 11⎠⎠      ⎝       ⎝ 11⎠        ⎝ 11⎠⎠      ⎝       ⎝ 11⎠        

π⎞               ⎛3⋅π⎞        ⎛3⋅π⎞              ⎛2⋅π⎞        ⎛2⋅π⎞           
─⎟          - cos⎜───⎟ + ⅈ⋅sin⎜───⎟           cos⎜───⎟ - ⅈ⋅sin⎜───⎟           
1⎠               ⎝ 11⎠        ⎝ 11⎠              ⎝ 11⎠        ⎝ 11⎠           
────── + ────────────────────────────── + ────────────────────────────── + ───
⎛3⋅π⎞⎞      ⎛       ⎛3⋅π⎞        ⎛3⋅π⎞⎞      ⎛       ⎛2⋅π⎞        ⎛2⋅π⎞⎞      
⎜───⎟⎟   11⋅⎜x + cos⎜───⎟ - ⅈ⋅sin⎜───⎟⎟   11⋅⎜x - cos⎜───⎟ + ⅈ⋅sin⎜───⎟⎟   11⋅
⎝ 11⎠⎠      ⎝       ⎝ 11⎠        ⎝ 11⎠⎠      ⎝       ⎝ 11⎠        ⎝ 11⎠⎠      

    ⎛2⋅π⎞        ⎛2⋅π⎞                ⎛π ⎞        ⎛π ⎞               ⎛π ⎞     
 cos⎜───⎟ + ⅈ⋅sin⎜───⎟           - cos⎜──⎟ - ⅈ⋅sin⎜──⎟          - cos⎜──⎟ + ⅈ⋅
    ⎝ 11⎠        ⎝ 11⎠                ⎝11⎠        ⎝11⎠               ⎝11⎠     
─────────────────────────── + ──────────────────────────── + ─────────────────
⎛       ⎛2⋅π⎞        ⎛2⋅π⎞⎞      ⎛       ⎛π ⎞        ⎛π ⎞⎞      ⎛       ⎛π ⎞  
⎜x - cos⎜───⎟ - ⅈ⋅sin⎜───⎟⎟   11⋅⎜x + cos⎜──⎟ + ⅈ⋅sin⎜──⎟⎟   11⋅⎜x + cos⎜──⎟ -
⎝       ⎝ 11⎠        ⎝ 11⎠⎠      ⎝       ⎝11⎠        ⎝11⎠⎠      ⎝       ⎝11⎠  

   ⎛π ⎞                 
sin⎜──⎟                 
   ⎝11⎠           1     
─────────── + ──────────
      ⎛π ⎞⎞   11⋅(x - 1)
 ⅈ⋅sin⎜──⎟⎟             
      ⎝11⎠⎠             
```

I think it would be better to use complex exponentials here, and even better to write the roots as powers of `exp(2*pi*I/11)`


