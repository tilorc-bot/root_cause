# 12446: integrate((2*x)**5638654, x) takes too long due to simplification 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12446](https://github.com/sympy/sympy/issues/12446) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2017-03-29 |
| **Updated** | 2019-03-11 |

## Body

The reason for delay is unnecessary simplification of the given expression and not in the integrator i.e. computation of `2**5638654`. 
Refer: PR #12407 
