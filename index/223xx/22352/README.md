# 22352: Getting rid of core.compatibility

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22352](https://github.com/sympy/sympy/issues/22352) |
| **State** | open |
| **Labels** | `Code quality`, `Deprecation Removal`, `core`, `utilities` |
| **Opened** | 2021-10-22 |
| **Updated** | 2022-02-04 |

## Body

core.compatibility was used to support both Python 2 and 3. However, it was also the location for some other support functions. Since only Python 3 is now supported, the remaining functions are moved to more suitable locations.

These are:

* `as_int` => `utilities.misc`
* `is_sequence` => `utilities.iterables`
* `iterable` => `utilities.iterables`
* `ordered` => `core.sorting`
* `default_sort_key` => `core.sorting`
