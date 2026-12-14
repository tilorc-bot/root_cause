# 15188: Create comprehensive set of output verification tests for the Autolev parser

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15188](https://github.com/sympy/sympy/issues/15188) |
| **State** | open |
| **Labels** | `parsing`, `physics.mechanics` |
| **Opened** | 2018-09-05 |
| **Updated** | 2018-09-05 |

## Body

The majority of the tests for the autolev parser are simply regression tests, i.e. they encode the current output such that future code will not alter that output. But we have never verified that the parser creates sympy code that generates the same output as the original autolev output. It is essential that we have output verification tests to ensure that SymPy is generating correct mathematical expressions (or at least ones that match autolev's assumed correct output). I've created an example output verification test in #15165 for a single simple autolev example. We need more tests that cover the entirety of the autolev/sympy functionality to ensure the correct results are generated.
