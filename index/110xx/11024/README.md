# 11024: dsolve should allow to pass in iterator for arbitrary constants

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11024](https://github.com/sympy/sympy/issues/11024) |
| **State** | open |
| **Labels** | `Easy to Fix`, `solvers.dsolve` |
| **Opened** | 2016-04-18 |
| **Updated** | 2026-10-25 |

## Body

Right now the arbitrary constants for `dsolve` are fixed to `numbered_symbols("C")`. There should be a flag to `dsolve` to pass in any iterator, similar to `cse`. 

