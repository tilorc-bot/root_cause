# 17894: `from sympy.sets.sets import *` breaks EmptySet

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17894](https://github.com/sympy/sympy/issues/17894) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-11-13 |
| **Updated** | 2019-11-17 |

## Body

Maybe I should not be doing that..., but if I do, then EmptySet is redefined as some class rather than the singleton instance:

```python
>>> from sympy import S                                                                                                          
>>> from sympy.sets.sets import *                                                                                                

>>> EmptySet                                                                                                                     
sympy.sets.sets.EmptySet

>>> S.EmptySet                                                                                                                   
EmptySet

>>> EmptySet == S.EmptySet                                                                                                       
False
```

Note:
```
>>> EmptySet() == S.EmptySet                                                                                                     
True
```

Is this just user error (for importing "random" SymPy paths) or is there a problem here?
