# 18453: Improve speed for naive algorithm for computing conjugacy classes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18453](https://github.com/sympy/sympy/issues/18453) |
| **State** | open |
| **Labels** | `Performance`, `combinatorics` |
| **Opened** | 2020-01-25 |
| **Updated** | 2020-04-27 |

## Body

> Here is a faster implementation of the same algorithm,
> In the case of S(10) it is roughly 4x faster on my computer.

https://github.com/sympy/sympy/pull/9160#issuecomment-82567054

>> What I read from @pernici's suggestion is that, it's about expanding the array-form computation inside the code.
>> I don't like such optimizations by code expansions. If you are willing to work on to achieve the same thing, but in more cleaner code, then I may agree on merging this.

> Fine I will work on this, and discuss with you about it, for the time being you can merge this. We will proceed with the optimizations in another PR.

https://github.com/sympy/sympy/pull/18354#issuecomment-578162134
https://github.com/sympy/sympy/pull/18354#issuecomment-578384303

Since I have merged #18354 even though it's not the most performant way, I open this thread to discuss how to boost such computations, and hopefully come up a solution that is as fast as @pernici's but with cleaner code.
