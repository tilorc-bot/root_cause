# 6016: Simplification of bessel functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6016](https://github.com/sympy/sympy/issues/6016) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2011-12-15 |
| **Updated** | 2015-04-17 |

## Body

```
Bessel functions satisfy tons of identities. To get answers in reasonably nice form, a special simplification function is probably necessary.

Also bessel functions could use some more convenience helpers, for example besseli(S(1)/2, x).expand(func=True) does nothing, whereas besseli(S(1)/2, x).rewrite(besselj).expand(func=True) expresses using trig functions.

A fairly simple, specific example is

In [69]: simplify(expand_complex(unpolarify(integrate(cos(a*x)/(x**4 + 1), (x, 0, oo), conds='none').rewrite(besselj).expand(func=True)).subs(gamma(S(5)/4), S(1)/4*gamma(S(1)/4)))).replace(sinh, lambda x: sinh(x).rewrite(exp)).replace(cosh, lambda x: cosh(x).rewrite(exp))
Out[69]: 
                                          ___  
                                       -╲╱ 2 ⋅a
        ⎛   ⎛  ___  ⎞      ⎛  ___  ⎞⎞  ────────
  ___   ⎜   ⎜╲╱ 2 ⋅a⎟      ⎜╲╱ 2 ⋅a⎟⎟     2    
╲╱ 2 ⋅π⋅⎜sin⎜───────⎟ + cos⎜───────⎟⎟⋅ℯ        
        ⎝   ⎝   2   ⎠      ⎝   2   ⎠⎠          
───────────────────────────────────────────────
                       4               

-- here the string of simplification functions has been choosen judiciously to get a particularly nice answer.


Many more examples can be found in test_meijerint.py and test_transforms.py.

In general goals of a besselsimp function should be to:

- express bessel functions in terms of trig/exp functions, where possible
- more importantly, get rid of various branch factors by rewriting in terms of other bessel functions
```

Original issue for #6016: http://code.google.com/p/sympy/issues/detail?id=2917
Original author: https://code.google.com/u/104531927090589914088/

