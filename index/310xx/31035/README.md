# 31035: Cleaning up the SymPy license

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31035](https://github.com/sympy/sympy/issues/31035) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-10 |
| **Updated** | 2026-11-17 |

## Body

There was some discussion at https://github.com/sympy/sympy/pull/30940 and https://github.com/sympy/sympy/pull/30362 from @moorepants about a concern that the SymPy license is now technically "BSD AND MIT" because some files in SymPy are licensed MIT. 

I'd like to do a cleanup of the files in SymPy so that we can simplify the license to just BSD. ClearlyDefined also indicates a lot of files in SymPy that have other kinds of BSD/MIT licenses from the main one https://clearlydefined.io/definitions/pypi/pypi/-/sympy/1.14.0

I think it should be possible to clean this up, either by removing or rewriting the files that don't have the base SymPy BSD license.
