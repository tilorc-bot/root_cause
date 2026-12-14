# 15568: Implement the prime number theorem

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15568](https://github.com/sympy/sympy/issues/15568) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2018-11-29 |
| **Updated** | 2020-05-23 |

## Body

Now that `primepi` is a class, it's possible to do things like `limit(primepi(x) * log(x) / x, x, oo)`. Of course, this isn't actually evaluated. This is a request and solicitation for ideas for making this and similar formulas give an explicit result.
