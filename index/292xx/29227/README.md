# 29227: Inconsistent behavior with refine handlers: when no simplification occurs sometimes they give `None` and sometimes they give back the original expression 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29227](https://github.com/sympy/sympy/issues/29227) |
| **State** | open |
| **Labels** | `assumptions`, `assumptions.refine` |
| **Opened** | 2026-02-23 |
| **Updated** | 2026-03-23 |

## Body

When no simplification can be performed, refine handlers either give back the same expression or `None` depending on the handler:

```python
from sympy import Q, atan2
from sympy.assumptions.refine import refine_atan2
from sympy.abc import x, y
refine_atan2(atan2(y,x), True) # atan2​(y,x)
```


```python
from sympy.assumptions.refine import refine_im
from sympy import Q, im
from sympy.abc import x
refine_im(im(x), True) # None
```

`refine` is designed in a way such that both behaviors lead to the same result. However, the handlers themselves are not internal functions so I think this is a problem. Users might want to use the handlers if they only want to target some types of simplifications similar to how `simplify` [recommends users to consider using only some of its handlers instead](https://docs.sympy.org/latest/modules/simplify/simplify.html#sympy.simplify.simplify.simplify): 
> Simplification is not a well defined term and the exact strategies this function tries can change in the future versions of SymPy. If your algorithm relies on “simplification” (whatever it is), try to determine what you need exactly - is it powsimp()?, radsimp()?, together()?, logcombine()?, or something else? And use this particular function directly, because those are well defined and thus your algorithm will be robust. 

In my opinion, refine handlers should just return the original expression as I think that makes the handlers easier to use and their code more readable. However, some discussion about what choice is better to make is probably a good idea. The decision to have most handlers return `None` when no simplification was performed and having `refine` understand that was clearly intentional and I'm not sure why that choice was made. 
