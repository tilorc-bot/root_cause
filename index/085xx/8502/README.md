# 8502: Rethink what abs(x).diff(x) returns

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8502](https://github.com/sympy/sympy/issues/8502) |
| **State** | open |
| **Labels** | `calculus`, `functions.elementary.piecewise` |
| **Opened** | 2014-11-22 |
| **Updated** | 2021-01-01 |

## Body

Currently it returns:

```
In [1]: abs(x).diff(x)
Out[1]: 
      d                 d        
re(x)⋅──(re(x)) + im(x)⋅──(im(x))
      dx                dx       
─────────────────────────────────
               │x│               
```

But based on this thread: https://groups.google.com/d/topic/sage-devel/6j-LcC6tpkE/discussion possibly more natural is to return:

```
In [2]: (x+conjugate(x))/(2*abs(x))
Out[2]: 
    _
x + x
─────
2⋅│x│
```

@asmeurer also said about the current behavior:

> The current expression is rather hard to work with (e.g., the integration algorithm can't do anything with it).

