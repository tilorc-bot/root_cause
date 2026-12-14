# 21453: Lambdify fails if index-variable contains backslash

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21453](https://github.com/sympy/sympy/issues/21453) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2021-05-10 |
| **Updated** | 2021-05-19 |

## Body

Dear all,

I've found the issues #7249. #7253 and #7310. But there still seems to be a problem, if the index-symbol's name contains a backslash:    

```python
import sympy as sy

# i = sy.symbols(r"\alpha", integer=True) # neither works
i = sy.Idx(r"\alpha")

z = sy.IndexedBase("z")

y = sy.Sum(z[i], (i,0,9))

fsy = sy.lambdify(z, y, modules="sympy")
# fnp = sy.lambdify(z, y, modules="numpy")
```

Removing the backslash and writing only `alpha` works fine. Besides, does the optional keyword argument `latex="..."` in sympy.symbols still exist? And is there maybe a list of allowed keyword arguments?

Kind regards and sorry if this is a duplicate. 
