# 30209: satask: Add benchmarks for early return and non-early return cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30209](https://github.com/sympy/sympy/issues/30209) |
| **State** | open |
| **Labels** | `assumptions`, `logic.algorithms` |
| **Opened** | 2026-08-03 |
| **Updated** | 2026-11-24 |

## Body

Depending on how
- https://github.com/sympy/sympy/issues/30206

is implemented, I can see it actually leading to performance regressions. So I think it's important that we benchmark relevant cases to make sure that doesn't happen. Here are some concerns that the benchmarks should be designed for:
- _early return speed_ The early return speed improvements will probably be pretty modest with only the changes proposed so far because we still need to check that the assumptions are consistent so there will still be an expensive sat solver call.
- _non-early return speed_ The proposed changes so far actually mean that there is a maximum of 3 possible sat solver calls instead of just 2. There should be cases to check for the three possible output cases of `satask` True, False, and None because depending on what satask outputs, that can change the number of sat solver calls. It's quite possible if not likely that the changes proposed so far will actually result in a performance regression for this type of call. If so, the changes are still probably important but we might want to wait on merging #30206 before further optimizations are made. 
- _memory usage on non-early return cases_ The proposed design involves doing a deep copy of the solver so these costs will likely go up.
