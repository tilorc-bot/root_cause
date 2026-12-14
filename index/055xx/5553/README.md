# 5553: Mul._eval_derivative should use the quotient rule when possible

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5553](https://github.com/sympy/sympy/issues/5553) |
| **State** | open |
| **Labels** | `Bug`, `calculus`, `core`, `imported` |
| **Opened** | 2011-06-07 |
| **Updated** | 2021-11-19 |

## Body

Right now, we have
```
In [1]: diff((x + 1)/(x - 2), x)
Out[1]: 
  1      x + 1  
───── - ────────
x - 2          2
        (x - 2) 
```
This is because it applied the product rule to (x+ 1)*(x - 2)**-1.  But it would be nice if it used the quotient rule ( http://en.wikipedia.org/wiki/Quotient_rule ), returning instead
```
In [2]: together(diff((x + 1)/(x - 2), x))
Out[2]: 
   -3   
────────
       2
(x - 2) 
```

This should be easy enough to do.  Just modify Mul._eval_derivative() to use the quotient rule if there is a denominator and the product rule otherwise. I don't know off the top of my head what the standard function for determining this and getting the numerator and denominator parts is (Chris, do you know?).

The only thing is, I'm not sure if this will break anything.  The only way to find out is to implement it and run the tests.

Original issue for #5553: http://code.google.com/p/sympy/issues/detail?id=2454
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

