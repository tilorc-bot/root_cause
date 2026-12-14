# 18089: Need AskExtendedPositiveHandler and AskExtendedNegativeHandler

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18089](https://github.com/sympy/sympy/issues/18089) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-12-21 |
| **Updated** | 2019-12-22 |

## Body

Sympy 1.5 introduces new old-assumptions, `is_extended_real`, `is_extended_positive` and `is_extended_negative`.

However, new-assumption only supports `Q.extended_real` only, and does not have `Q.extended_positive` and `Q.extended_negative` handlers yet.

These should be added, I believe.
