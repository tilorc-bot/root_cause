# 23197: More test markers and fixtures (and move to pytest?)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23197](https://github.com/sympy/sympy/issues/23197) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2022-03-02 |
| **Updated** | 2022-03-13 |

## Body

As discussed [here](https://github.com/sympy/sympy/pull/22522#issuecomment-1056034274), it would be useful to be modify the test structure a bit.

There are some different possibilities, so I expect an initial discussion here before it is possible to take actions.

* Add a too_slow-marker for tests that are simply too slow to be executed as part of the CI, typically tests that are now marked as `@SKIP("slow")`, `@SKIP("Too slow for @slow")`, and  `skip("Too slow for travis.")` should use this instead.
* Add a hanging-marker for tests that are currently hanging (or just are really slow, who knows?).

There is a possibility to add test fixtures as an option to testing imports of libraries in the code. By creating a test fixture called np, one can simply add np as an argument to the test and then the test will be skipped if numpy is not available (of course the fixture np should check and behave correctly). This can be useful for all the current tests possibly skipping as part of not finding a library. Possibly one can do that for e.g. C compilers as well.

Someone can probably fill in the details about our testing infrastructure. It seems like we are not using pytest directly, although it is possible to run the tests using pytest. Maybe we should try to fully migrate to only using pytest?
