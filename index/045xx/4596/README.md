# 4596: Remove automatic distribution 2*(x + y) => 2*x + 2*y

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4596](https://github.com/sympy/sympy/issues/4596) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2009-06-29 |
| **Updated** | 2026-12-05 |

## Body

```
I am not sure if this was done intentionally, but the following inconsistent output exists:
>>> print -(x+y)/z
(-x - y)/z
>>> print (x+y)/-z
-(x + y)/z

Normally we wouldn't want to distribute numbers from the denominator, such as 
>>> print (x+y)/(2*z) # We don't want this
(x/2 + y/2)/z

but I think there should be an exception for when the coefficient of the denominator is NegativeOne.  

I have attached a patch that fixes this, but it breaks tests.  I don't have time to look into the tests, so unless someone 
wants to look into this, it will have to stay the way that it is.
```

Original issue for #4596: http://code.google.com/p/sympy/issues/detail?id=1497
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

