# 11259: [geometry] Proposed renaming of functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11259](https://github.com/sympy/sympy/issues/11259) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2016-06-19 |
| **Updated** | 2019-03-16 |

## Body

There are several functions in the `geometry` module that start with `is_` or `are_`.  This leads to confusing when using functions both as class methods and instance methods.  For example, if `l1,l2` are lines, `l1.is_parallel(l2)` makes English sense, but `Line.is_parallel(l1, l2)` makes less sense.  This has resulted in some people filing bug reports to change the name of `is_` to `are_`.... I propose stripping the prefix all together and thus avoiding the confusion and awkward English.

For example:
- `.is_parallel` -> `.parallel`
- `.are_concurrent` -> `.concurrent`
- `.are_coplanar` -> `.coplanar`
- `.is_collinear` -> `.collinear`

etc.  I am not familiar enough with the rest of SymPy to know if prefixing with `is_` and `are_` is a common convention that needs to be preserved.

If this is deemed a good idea, the reasonable course of action would be to create the newly named function, make the old names a direct copy of the new names and deprecate them.  Alternatively, some lookup-magic could be used to strip off a prefix of `is_` or `are_` and then lookup the function.  This would mean `Line.is_collinear == Line.are_collinear == Line.collinear` and the binding would be created at runtime.

