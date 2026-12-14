# 22141: Symengine.Dummy isn't simpified correctly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22141](https://github.com/sympy/sympy/issues/22141) |
| **State** | open |
| **Labels** | `SymEngine` |
| **Opened** | 2021-09-23 |
| **Updated** | 2021-09-24 |

## Body

Found by @mostlyaman in https://github.com/sympy/sympy/pull/21988#issuecomment-924131247, the simpification of `Dummy` from `symengine` to `sympy` gives incorrect conversion.

https://github.com/symengine/symengine.py/blob/5d49ad3b093ddce56ed13568b256dd74b8eae61d/symengine/lib/symengine_wrapper.pyx#L1263-L1265

The problem is in line 1265 above, the `Dummy` conversion takes the dummy name of symengine type which gives it two underscores, since it is doing something like `Dummy(_name)`.

The optimal fix may be to ignore the underscore by doing something like
```
return sympy.Dummy(str(self)[1:])
```
