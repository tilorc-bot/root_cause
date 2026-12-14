# 24191: `RecursiveSeq` `interval` property doesn't return an `Interval`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24191](https://github.com/sympy/sympy/issues/24191) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2022-10-28 |
| **Updated** | 2022-10-28 |

## Body

The `RecursiveSeq` function doesn't return an `Interval` object when using the `interval` property:

https://github.com/sympy/sympy/blob/26f7bdbe3f860e7b4492e102edec2d6b429b5aaf/sympy/series/sequences.py#L900

This is inconsistent with `SeqExpr` which returns an `Interval` object even with the same values as `RecursiveSeq` would return ([0, oo]):

https://github.com/sympy/sympy/blob/26f7bdbe3f860e7b4492e102edec2d6b429b5aaf/sympy/series/sequences.py#L448

This also causes an error when running `SeqAdd` on 2 `RecursiveSeq` objects.
