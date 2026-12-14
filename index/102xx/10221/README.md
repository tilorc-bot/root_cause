# 10221: Deprecate var() for non-interactive use?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10221](https://github.com/sympy/sympy/issues/10221) |
| **State** | open |
| **Labels** | `Needs Decision`, `core` |
| **Opened** | 2015-12-09 |
| **Updated** | 2019-03-20 |

## Body

A lot of people use `var` to create symbols, but it's not recommended usage except when working interactively. `var` works by injecting variables in the namespace which is unpythonic and can have unexpected consequences. 

Should we raise a warning when var is used in a non-interactive usage? See http://stackoverflow.com/q/2356399/161801 for how we can check for this. 

