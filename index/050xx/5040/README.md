# 5040: Objects that know how to combine themselves

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5040](https://github.com/sympy/sympy/issues/5040) |
| **State** | open |
| **Labels** | `Enhancement`, `core`, `imported` |
| **Opened** | 2010-05-16 |
| **Updated** | 2021-11-19 |

## Body

This is related to issue #5007 .  When I met with Ondrej last summer, we worked on a core where 
objects knew how to combine themselves with respect to Mul and Add.  See the handler branch at http://github.com/certik/sympyx/ .  The idea originally stemmed from issue #4435 , but we soon 
discovered that it also simplifies the logic for things like O() (the order function), and oo, which 
combine abnormally with respect to Mul and Add.  This could also be useful for issue #5039 , so that 
the units could tell Mul that they need to stay together without Mul explicitly having to know about 
units.  Right now, Mul.flatten is cluttered with code for handling all these things, and the only way 
to handle additional classes is to either completely separate them from Basic (as with Poly), or to 
add more special case code in Mul.flatten.  

Anyway, if we ever rework the core as suggested in issue #5007 or elsewhere, we should also look 
into doing this too.

Original issue for #5040: http://code.google.com/p/sympy/issues/detail?id=1941
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #4435, #5039, #5007

