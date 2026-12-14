# 7089: The --enhance-asserts option to bin/test gives the wrong line numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7089](https://github.com/sympy/sympy/issues/7089) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `Wrong Result`, `imported` |
| **Opened** | 2013-08-27 |
| **Updated** | 2021-11-19 |

## Body

```
$./bin/test _risch -E
==================================================================== test process starts =====================================================================
executable:         /Users/aaronmeurer/anaconda3/bin/python  (3.3.2-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       python
random seed:        95992403
hash randomization: on (PYTHONHASHSEED=3490253015)

sympy/integrals/tests/test_risch.py[31] ..............F................                                                                                 [FAIL]

______________________________________________________________________________________________________________________________________________________________
___________________________________ sympy/integrals/tests/test_risch.py:test_integrate_hyperexponential_returns_piecewise ____________________________________
  File "/users/aaronmeurer/documents/python/sympy/sympy/sympy/integrals/tests/test_risch.py", line 1879, in test_integrate_hyperexponential_returns_piecewise
AssertionError:
(Piecewise((y, log(x) == 0), (exp(y*log(x))/log(x), True)), z, True) ==
Piecewise((y, log(x) == 0), (exp(x*log(y))/log(x), True))

==================================================== tests finished: 30 passed, 1 failed, in 7.05 seconds ====================================================
DO *NOT* COMMIT!
sympyrisch_subs*$%$./bin/test _risch
==================================================================== test process starts =====================================================================
executable:         /Users/aaronmeurer/anaconda3/bin/python  (3.3.2-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       python
random seed:        44063473
hash randomization: on (PYTHONHASHSEED=1520260627)

sympy/integrals/tests/test_risch.py[31] ..............F................                                                                                 [FAIL]

______________________________________________________________________________________________________________________________________________________________
___________________________________ sympy/integrals/tests/test_risch.py:test_integrate_hyperexponential_returns_piecewise ____________________________________
  File "/users/aaronmeurer/documents/python/sympy/sympy/sympy/integrals/tests/test_risch.py", line 344, in test_integrate_hyperexponential_returns_piecewise
    Eq(log(x), 0)), (exp(log(y)*x)/log(x), True), z, True))
AssertionError

==================================================== tests finished: 30 passed, 1 failed, in 6.91 seconds ====================================================
DO *NOT* COMMIT!

The 344 line number is the correct one.
```

Original issue for #7089: http://code.google.com/p/sympy/issues/detail?id=3990
Original author: https://code.google.com/u/asmeurer@gmail.com/

