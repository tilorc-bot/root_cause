# 4242: sympy.test(), improve collecting tests

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4242](https://github.com/sympy/sympy/issues/4242) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2008-10-09 |
| **Updated** | 2021-11-19 |

## Body

bc.. Currently the test file is imported when it is actually being tested.

Instead, all test files should be imported and parsed first (but no test
function will be executed at this point -- only the global module stuff).
Then the total number of tests and the number of tests per module will be
calculated and together with names a unique hash will be calculated and it
could be printed out on a special option, e.g.

bin/test --info

will only print this information, but no tests will actually be run. This
is useful to quickly determine if all tests were collected. This hash can
then be published with each release, or even hardcoded inside sympy at each
release (or even at each commit that changes tests?).

Then, during the testing phase, a useful progressbar should be printed out
so that one can quickly determine how many tests still need to be run.

p. Original issue for "#4242":https://github.com/sympy/sympy/issues/4242: "http://code.google.com/p/sympy/issues/detail?id=1143":http://code.google.com/p/sympy/issues/detail?id=1143

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

p. Referenced issues: "#4243":https://github.com/sympy/sympy/issues/4243

