# 27818: Should `sqrt(x) >= 0` simplify to true in general?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27818](https://github.com/sympy/sympy/issues/27818) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-24 |
| **Updated** | 2025-03-25 |

## Body

I previously reported [an issue that `sqrt(x) >= 0` doesn't simply when `sqrt(x)` is assumed to be real](#27750), but upon further thinking, I think that maybe this should be able to happen in general, even if it is not assumed to be real. The reason it doesn't simplify currently is that if `x < 0`, `sqrt(x)` will be imaginary and relationals are undefined for complex. But this comes up a lot with what I am doing, and results in unnecessarily complex expressions that could just simplify to true or false. Since it only differs when the result is undefined, should it just simplify to true?
