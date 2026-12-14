# 17598: Function class documentation in Sphinx don't show parameters

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17598](https://github.com/sympy/sympy/issues/17598) |
| **State** | open |
| **Labels** | `Documentation`, `GSoD` |
| **Opened** | 2019-09-09 |
| **Updated** | 2020-03-23 |

## Body

For example at https://docs.sympy.org/dev/modules/functions/special.html. It says things like

```
class sympy.functions.special.delta_functions.DiracDelta
```

It would be better if it said

```
class sympy.functions.special.delta_functions.DiracDelta(arg, k=0)
```

I don't know how easy it is to fix. We already define `__signature__` so maybe it's a Sphinx issue that it should be reading that. 

CC @sympy/gsod 
