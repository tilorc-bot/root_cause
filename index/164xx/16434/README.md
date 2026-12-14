# 16434: Ideas : Better random testing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16434](https://github.com/sympy/sympy/issues/16434) |
| **State** | open |
| **Labels** | `Enhancement`, `Testing` |
| **Opened** | 2019-03-25 |
| **Updated** | 2019-03-25 |

## Body

Well, I see some random tests are failing, but they are too difficult to debug.

e.g #16288, #14481

I only understand that RNG changes the state every time it computes, and in that is the case, if our only clue is the random seed, the test may have to follow lengthy steps run in the way exactly how the travis do, only to inspect it.

And also, there is a suspicion that random test may create spurious coverage #16196

I think it may be better to

1. Make more verbose log for random tests, so it may print the exact expression which had failed the testing.

2. We may have to categorize random tests, like using `@randtest`, and all random tests can be collected and run in a separate travis stage. It will be good if there is a pytest equivalent wrapper for that.
