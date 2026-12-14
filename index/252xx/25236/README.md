# 25236: Better representation of Transfer Function expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25236](https://github.com/sympy/sympy/issues/25236) |
| **State** | open |
| **Labels** | `GSoC`, `physics.control` |
| **Opened** | 2023-06-13 |
| **Updated** | 2025-12-29 |

## Body

```
 >>> sys6  # Final unevaluated Feedback object
Feedback(Series(TransferFunction(1, s + 10, s), TransferFunction((s + 1)**3*(s + 2)*(s + 6)**2*(s**2 + 1)*(-(s + 1)**2*(s**2 + 1) +
(s + 2)*(s + 6)*(s**2 + 4*s + 4))*(s**2 + 4*s + 4)**2, (s + 1)*(s + 6)*(-(s + 1)**2*(s**2 + 1) + (s + 2)*(s + 6)*(s**2 + 4*s + 4))*
((s + 1)**2*(s + 6)*(-(s + 1)**2*(s**2 + 1) + (s + 2)*(s + 6)*(s**2 + 4*s + 4))*(s**2 + 4*s + 4) + (s + 1)*(s + 2)*(s + 6)*(2*s + 12)*
(s**2 + 1)*(s**2 + 4*s + 4))*(s**2 + 4*s + 4), s)), TransferFunction(1, 1, s), -1)
```
Derived from this [comment](https://github.com/sympy/sympy/pull/25227#discussion_r1225768465), The current representation looks confusing and to be discussed in further phases of my GSOC project for possible improvements.

Any suggestions on this are appreciated.
