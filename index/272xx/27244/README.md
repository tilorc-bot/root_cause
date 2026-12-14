# 27244: Show where imports are coming from in lambdify docstrings

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27244](https://github.com/sympy/sympy/issues/27244) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2024-11-10 |
| **Updated** | 2024-11-11 |

## Body

Pulled out from the discussion at https://github.com/sympy/sympy/issues/27216#issuecomment-2466964221.

It would be useful if the docstring of a lambdified function showed what namespace(s) the functions in the function came from. Something like

```
from numpy import cos

def lambdify1(a):
    return cos(a)
```

It would also be nice if this could be added to the linecache, but I don't know if that supports adding things outside of the function definition. 

I'm not sure how hard this is to implement currently. As an aside, though, I also wonder if only adding the functions that are needed to the function's `globals` would make any difference in runtime performance. Right now we just dump everything from `import *` in there. 
