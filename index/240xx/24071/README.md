# 24071: sympy/core/tests/test_numbers.py:test_numpy_to_float fails on PPC64 architecture ("double-double" ABI)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24071](https://github.com/sympy/sympy/issues/24071) |
| **State** | open |
| **Labels** | `core`, `core.numbers` |
| **Opened** | 2022-09-20 |
| **Updated** | 2022-09-27 |

## Body

```
In [3]: sympy.test("sympy/core/tests/test_numbers.py")
=================================================================== test process starts ====================================================================
executable:         /usr/bin/python3.10  (3.10.6-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       python 
numpy:              1.22.4
random seed:        17441784
hash randomization: on (PYTHONHASHSEED=2262671868)

sympy/core/tests/test_numbers.py[107] ..........................................................................f......................F.........     [FAIL]

____________________________________________________________________________________________________________________________________________________________
___________________________________________________ sympy/core/tests/test_numbers.py:test_numpy_to_float ___________________________________________________
Traceback (most recent call last):
  File "/usr/lib/python3.10/site-packages/sympy/core/tests/test_numbers.py", line 2142, in test_numpy_to_float
    check_prec_and_relerr(x, Rational(2, 3))
  File "/usr/lib/python3.10/site-packages/sympy/core/tests/test_numbers.py", line 2135, in check_prec_and_relerr
    assert abs((x - y)/y) < 2**(-(prec + 1))
AssertionError

======================================== tests finished: 105 passed, 1 failed, 1 expected to fail, in 4.11 seconds =========================================
DO *NOT* COMMIT!
Out[3]: False
```
