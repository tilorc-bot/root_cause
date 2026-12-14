# 22176: InconsistentAssumptions thrown when assigning an assumption to None?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22176](https://github.com/sympy/sympy/issues/22176) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2021-09-29 |
| **Updated** | 2021-09-30 |

## Body

Occasionally, I get an `InconsistentAssumptions` error.
Looking at it in a debugger I found this (https://github.com/sympy/sympy/blob/master/sympy/core/assumptions.py#L499):
```python
    # Store None into the assumptions so that recursive attempts at
    # evaluating the same fact don't trigger infinite recursion.
    assumptions._tell(fact, None)
```
At this point in the run, `fact='zero'` and` assumptions['zero']=False`.

Then `assumptions._tell()` does this (https://github.com/sympy/sympy/blob/master/sympy/core/facts.py#L487):
```python
if k in self and self[k] is not None:
            if self[k] == v:
                return False
            else:
                raise InconsistentAssumptions(self, k, v) # <-- This happens because self['zero']=False
        else:
            self[k] = v
            return True
```

Should there be some special logic when attempting to assign `None` to an existing value?  
Like this:
```python
    # Store None into the assumptions so that recursive attempts at
    # evaluating the same fact don't trigger infinite recursion.
    if fact not in assumptions:
        assumptions._tell(fact, None)
```
Or is the code already doing the right thing and there's some other possible explanation for what's going on here?
