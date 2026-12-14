# 10987: plotting.intervalmath test fails (problem with float rounding)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10987](https://github.com/sympy/sympy/issues/10987) |
| **State** | open |
| **Labels** | `Testing`, `floats`, `plotting` |
| **Opened** | 2016-04-09 |
| **Updated** | 2019-03-19 |

## Body

latest sympy master branch
numpy 1.11.0
Python 3.5.1
Win10 x64

sympy\plotting\intervalmath\tests\test_interval_functions.py
test_tan() fails:

``` python
Failure
Traceback (most recent call last):
  File "C:\Anaconda\envs\sympy\lib\unittest\case.py", line 58, in testPartExecutor
    yield
  File "C:\Anaconda\envs\sympy\lib\unittest\case.py", line 600, in run
    testMethod()
  File "C:\Anaconda\envs\sympy\lib\site-packages\nose\case.py", line 198, in runTest
    self.test(*self.arg)
  File "C:\Users\vasdommes\Source\Repos\sympy\sympy\plotting\intervalmath\tests\test_interval_functions.py", line 173, in test_tan
    assert a.end == np.tan(np.pi / 4)
AssertionError
```

If fact this test should pass: `a.end - np.tan(np.pi / 4)` evaluates to `1.11022302463e-16`, so it's just rounding error.
I assume that test should use something like `numpy.isclose()` (or py3.5. `math.isclose()`) instead of `==`.

