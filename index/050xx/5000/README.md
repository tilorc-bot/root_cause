# 5000: Reorganizing action verbs in sympy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5000](https://github.com/sympy/sympy/issues/5000) |
| **State** | open |
| **Labels** | `Bug`, `imported` |
| **Opened** | 2010-04-15 |
| **Updated** | 2024-12-29 |

## Body

```
The original discussion happened here: http://groups.google.com/group/sympy/browse_thread/thread/59e5dfb987963204/eca6fd634 4bd3024?lnk=gst&q=action+verb#eca6fd6344bd3024

The conclusion is this:

Take the following global functions:

simplify 
nsimplify 
*simp = combsimp/hypersimp/powsimp/radsimp/ratsimp/trigsimp
refine
cancel 
invert 
apart 
collect 
separate 
together 
factor

And make them 3 line methods of sympy.core.expr.Expr.  The implementation of each of these 
should follow the same pattern the Expr.integrate does (local import of the global function and 
call it).

For now, we are leaving N(), .evalf() and .n() alone.

Still don't know what we want to do with the following that are only methods of Expr (not global 
functions):

subs 
doit 
nseries
lseries
fdiff  # Aaron said this shouldn't be a global function 
extract_multiplicatively  # Again, should not be a global function

Should subs/doit/nseries/lseries be global functions?  Let's wait on that.

Also I don't think we can have the methods copy the docstrings of the global functions because 
that would require importing the global function at the top of sympy.core.expr, which we DON'T 
want to do.
```

Original issue for #5000: http://code.google.com/p/sympy/issues/detail?id=1901
Original author: https://code.google.com/u/110706953761515533762/
Original owner: https://code.google.com/u/110706953761515533762/

