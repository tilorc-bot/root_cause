# 15166: Don't change the case of autolev variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15166](https://github.com/sympy/sympy/issues/15166) |
| **State** | open |
| **Labels** | `Easy to Fix`, `parsing`, `physics.mechanics` |
| **Opened** | 2018-08-29 |
| **Updated** | 2024-04-20 |

## Body

Currently the autolev parser converts all autolev variables into lower case python equivalents. This introduces cognitive overload for the reader of the two code versions. Autolev is case insensitive but an author of the autolev code may (and is likely) to use case when writing the code to help with readability. When we convert everything to lower case it is hard to read both sets of code and check for errors etc. We should not change the case of the Autolev code (even though python style guides recommend lower case variables). This could be an option in the parser, but the default should be to not change case.

@NikhilPappu do you have thoughts on this?
