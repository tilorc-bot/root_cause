# 5386: factorization of rationals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5386](https://github.com/sympy/sympy/issues/5386) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys`, `simplify` |
| **Opened** | 2011-04-19 |
| **Updated** | 2021-11-19 |

## Body

```
I was trying to integrate the following expression:

Integral(simplify(sqrt(2+t**(-2)+t**2)),t).doit()

but it failed because the expression was not correctly simplified. The integrand is simplified in this way:

simplify(sqrt(2+t**(-2)+t**2)
   _______________
  /        2    4 
\/  1 + 2*t  + t  
------------------
       |t|        

but the numerator is not factorized. If I do factor(that expression without the radical) I get
    1     2
2 + -- + t 
     2     
    t      
and I'm getting this because the expression isn't a polinomial, but it can be simplified if I factor the numerator and denominator separately:

v = together(2+t**(-2)+t**2)
sqrt(factor(numer(v))/denom(v))
     2
1 + t 
------
  t   

Declaring t as real and positive and assuming t positive. And, after that the integral is computed correctly and returns
          2
         t 
log(t) + --
         2 
as expected. Simplify() should do all these for me.
```

Original issue for #5386: http://code.google.com/p/sympy/issues/detail?id=2287
Original author: https://code.google.com/u/103315250794321023254/

