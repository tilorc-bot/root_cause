# 24921: Splits in CI jobs are uneven and therefore inefficient

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24921](https://github.com/sympy/sympy/issues/24921) |
| **State** | open |
| **Labels** | `CI` |
| **Opened** | 2023-03-16 |
| **Updated** | 2023-03-16 |

## Body

Following https://github.com/sympy/sympy/pull/24291, changed the test splitting to use pytest-split, the length of time spent on different splits of the same CI job are significantly different. An example is:

```
tests-latest (1): 5m47s
tests-latest (2): 13m55s
tests-latest (3): 5m14s
tests-latest (4): 21m23s
```

See [this comment](https://github.com/sympy/sympy/pull/24291#issuecomment-1470803552), from which the above results are taken.

The test splits can be made more even by introducing a `.test_durations` file. This was originally in #24291 but was removed following review. [This comment](https://github.com/sympy/sympy/pull/24291#issuecomment-1327305446) suggests an alternative approach:

> I'll review a bit closer later, but glancing over this I noticed that the durations file is quite heavy. I'm generally a strong -1 on checking in generated/binary/often-changing measurements directly into our source repo (a fresh checkout of SymPy is already way too big due to binary files having been added and removed in the past).
>
> So if we want to keep track of that data I think it should be stored outside the repository, exactly how I leave for others to decide, but a separate repo might be the easiest (or git-lfs, or simply a submodule into which we force-push and delete old commits).
>
> This was something we ran up against when we added: https://github.com/sympy/sympy/blob/master/.ci/durations.json
>
> And this is the reason that file only tracks the slowest running tests by name, and don't register actual runtimes. The downside is that the file is often out of date (even though diffs applied to it should remain manageable, having little to no impact on repo size growth).
