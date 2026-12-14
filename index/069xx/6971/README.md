# 6971: Wrong printing in SymPy Live

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6971](https://github.com/sympy/sympy/issues/6971) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Live`, `imported` |
| **Opened** | 2013-06-08 |
| **Updated** | 2021-11-19 |

## Body

```
Try playing with the example at http://docs.sympy.org/tutorial/tutorial/simplification.html#example-continued-fractions , particularly the part at the very bottom.  The frac object prints as one thing in LaTeX, but if you do "print frac", you get what it actually is, which is different.  I've uploaded a screenshot. Notice how the printed expression is different from the LaTeX one (the apart expression is different, which you can verify is not the same as the first one).

My guess is that this has something to do with pickling, similar to issue 5686 .
```

Original issue for #6971: http://code.google.com/p/sympy/issues/detail?id=3872
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5686

