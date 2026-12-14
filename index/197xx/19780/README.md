# 19780: Should DiracDelta(0) be positive?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19780](https://github.com/sympy/sympy/issues/19780) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-07-15 |
| **Updated** | 2020-07-18 |

## Body

RIght now, `DiracDelta(0).is_positive` return `None`. Should be `True`?
