# 13356: How do I get confidence intervals from a Random Variable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13356](https://github.com/sympy/sympy/issues/13356) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2017-09-27 |
| **Updated** | 2025-04-05 |

## Body

I have a Continuous Random Variable, with a given pdf, for example:
 Z = Normal('Z', 0, 1)
I want to have confidence intervals or, more generally, quantiles from this distribution.
How can I get them?
I see that in a previous version of the library there was a "distribution.confidence" method, but it has been deprecated. What's the new way to deal with this?
