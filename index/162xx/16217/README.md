# 16217: Integrals with abs much slower recently

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16217](https://github.com/sympy/sympy/issues/16217) |
| **State** | open |
| **Labels** | `Performance`, `functions.elementary.piecewise`, `integrals` |
| **Opened** | 2019-03-09 |
| **Updated** | 2019-04-03 |

## Body

The following test was added in #15710

https://github.com/sympy/sympy/blob/8fc3b3a96b9f982ed6dc8f626129abee36bcda95/sympy/integrals/tests/test_integrals.py#L1480-L1487

In #16216 I marked it as slow as it took at least 100 seconds to run the test depending on Python version.

When I revisited the run times of tests in #16010 it was not close to being that slow as I marked everything taking more than 10 seconds as slow.

Hence, something merged in the last two weeks has severely slowed this down.
