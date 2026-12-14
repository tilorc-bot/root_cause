# 19887: Matrix exponential performance regression compared to 1.4

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19887](https://github.com/sympy/sympy/issues/19887) |
| **State** | open |
| **Labels** | `Performance`, `matrices` |
| **Opened** | 2020-08-04 |
| **Updated** | 2025-04-14 |

## Body

@oscarbenjamin I'm following up on a comment you wrote in our recent discussion on a performance regression (#19532). The performance regression has been partially fixed by the dotprodsim flag in 1.6.1, but compared to sympy 1.4, matrix exponentials are still ~4x slower. This seems to be consistent with your own benchmarking results (https://github.com/sympy/sympy/issues/19199#issue-607018657).

However, you mentioned use of a DomainMatrix to make things faster, and I noticed that this was recently merged with #18844. When I convert my original example matrix (https://github.com/sympy/sympy/issues/19532#issuecomment-643119156) to a DomainMatrix and then feed it to sympy.exp(), I get an exception: "TypeError: unhashable type: 'DomainMatrix'".

Perhaps I am using the concept wrong? Thanks in advance for any pointers.
