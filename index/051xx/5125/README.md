# 5125: Exact, algebraic, and integer_power substitution

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5125](https://github.com/sympy/sympy/issues/5125) |
| **State** | open |
| **Labels** | `Enhancement`, `Matching`, `imported` |
| **Opened** | 2010-08-17 |
| **Updated** | 2015-04-17 |

## Body

```
This has been discussed several times, but I don't think an issue has ever been created for it.  There needs to be a way to bypass all the algebraic tricks that subs uses, such as these:

In [1]: exp(2*x).subs(exp(x), y)
Out[1]: 
 2
y 

In [2]: (x + 1).subs(x + 2, y)
Out[2]: -1 + y

The first one in particular was screwing me up for the Risch Algorithm ( issue 5109 ), so I had to temporarily disable entirely it in my branch.  

Now don't get me wrong. There are times when I want subs to be as smart as possible (there are cases of this in the Risch Algorithm too, actually), but there are also times when I don't.  So there needs to be a flag expr.subs(old, new, exact=True) that only does substitution if the expression old is exactly in expr.
```

Original issue for #5125: http://code.google.com/p/sympy/issues/detail?id=2026
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5109, #4935
Original owner: https://code.google.com/u/asmeurer@gmail.com/

