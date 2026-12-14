# 6336: cancel() should use ratsimpmodprime when necessary

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6336](https://github.com/sympy/sympy/issues/6336) |
| **State** | open |
| **Labels** | `Bug`, `Wrong Result`, `imported`, `polys`, `simplify` |
| **Opened** | 2012-04-22 |
| **Updated** | 2021-11-19 |

## Body

```
Now that we have rational simplification modulo a prime ideal, we should apply it with cancel().  For example:

In [87]: cancel((p**2 + 1)/(I*p - 1))
Out[87]: 
  2    
 p  + 1
───────
ⅈ⋅p - 1

In [88]: ratsimpmodprime((p**2 + 1)/(i*p - 1), [i**2 + 1])
Out[88]: 
-(i - p)
────────
   i    

Note that we have to have to apply a dummy for I.  In reality, we should make ratsimpmodprime work with the Polys directly.

Tom, am I missing any problems with this plan?

By the way, the only reason we get the wrong result with cancel() is that we allow I to be a generator in the polys, even though many of the algorithms require that the generators be algebraically independent.
```

Original issue for #6336: http://code.google.com/p/sympy/issues/detail?id=3237
Original author: https://code.google.com/u/asmeurer@gmail.com/

