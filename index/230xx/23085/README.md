# 23085: Couple of thoughts on benchmark results in PRs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23085](https://github.com/sympy/sympy/issues/23085) |
| **State** | open |
| **Labels** | `CI` |
| **Opened** | 2022-02-16 |
| **Updated** | 2025-05-12 |

## Body

This is what we now see:

![image](https://user-images.githubusercontent.com/276007/154252825-5d741ad4-97d0-4d25-a3be-3f0b539d0b03.png)

This is great new feature but there are a couple of things that confuse me or don't seem so ideal.

1. Green is usually associated with positive or good results, but the good results are shown in red. I recommend swapping the colors.
2. The output shows slowdowns wrt to the tip of master and wrt the prior released version. The output regarding the prior released version is mostly just noise for the PR developer because that vast majority of the time the slowdowns/speedups are due to something else that has been merged in master since the prior release. I think we should only show the slowdowns compared to master in the PR report, as that is most relevant, i.e. "is my PR slowing things down". The benchmarks comparing to the prior release only need to be computed when we are making a new release to see if any slowdowns snuck in. 
