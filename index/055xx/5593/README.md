# 5593: Lambdify tests fail if run twice in the same session with cache on

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5593](https://github.com/sympy/sympy/issues/5593) |
| **State** | open |
| **Labels** | `Bug`, `core.cache`, `imported` |
| **Opened** | 2011-06-16 |
| **Updated** | 2021-11-19 |

## Body

```
In [3]: test("lambdify")
============================= test process starts ==============================
executable:   /sw/bin/python  (2.7.2-final-0)
ground types: gmpy

sympy/utilities/tests/test_lambdify.py[32] .......f........................ [OK]

======= tests finished: 31 passed, 1 expected to fail, in 20.34 seconds ========
Out[3]: True

In [5]: test("lambdify")
============================= test process starts ==============================
executable:   /sw/bin/python  (2.7.2-final-0)
ground types: gmpy

sympy/utilities/tests/test_lambdify.py[32] .......f.....................F.. 
                                                                          [FAIL]

________________________________________________________________________________
_______________ sympy/utilities/tests/test_lambdify.py:test_imps _______________
  File "/users/aaronmeurer/documents/python/sympy/sympy/sympy/utilities/tests/test_lambdify.py", line 295, in test_imps
    assert not hasattr(func, '_imp_')
AssertionError

=== tests finished: 30 passed, 1 failed, 1 expected to fail, in 1.77 seconds ===
DO *NOT* COMMIT!

But they both pass if you turn the cache off.  This is because it's caching the _imp_ of Function('myfunc').  For some reason, if you run the whole test suite twice, it does not fail the second time.
```

Original issue for #5593: http://code.google.com/p/sympy/issues/detail?id=2494
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/asmeurer@gmail.com/

