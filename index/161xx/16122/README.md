# 16122: Use @skip instead of "too slow for Travis"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16122](https://github.com/sympy/sympy/issues/16122) |
| **State** | open |
| **Labels** | `Testing`, `Travis` |
| **Opened** | 2019-03-01 |
| **Updated** | 2019-03-02 |

## Body

Currently a number ot tests are marked as being "too slow for Travis". Those tests should instead be skipped using `@skip` or some other marker so that they skipped by default both with bin/test and pytest when run locally as well as when run on Travis.

The idea that these tests are too slow for Travis but not too slow for local tests is the wrong way round since few contributors run the full test suite locally. Including these tests by default will only further discourage people from local testing. Once a test becomes too slow for Travis it is no longer checked before merging so it will only be occasionally run by someone digging in to a particular part of the code. It should ideally be possible to conveniently run those tests but they should be disabled by default in all setups.

As an example [this test](https://github.com/sympy/sympy/blob/9632fa5bdf9beb3ddc95130b202ced9d0af8b199/sympy/solvers/tests/test_ode.py#L1860) takes so long I haven't waited to see it finish. It is `XFAIL` precisely because it hangs - that's the bug! We shouldn't attempt to run that test until the bug is fixed.
