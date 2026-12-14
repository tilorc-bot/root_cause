# 21802: Units tests fail if ran in random order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21802](https://github.com/sympy/sympy/issues/21802) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2021-07-30 |
| **Updated** | 2021-08-04 |

## Body

```
$./bin/test --random sympy/physics/units/tests/test_quantities.py
========================================================================== test process starts ==========================================================================
executable:         /Users/aaronmeurer/anaconda3/bin/python  (3.8.6-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       gmpy 2.1.0b1
numpy:              1.20.2
random seed:        23994651
hash randomization: on (PYTHONHASHSEED=2410417136)

sympy/physics/units/tests/test_quantities.py[27] ...........F..............f                                                                                       [FAIL]

_________________________________________________________________________________________________________________________________________________________________________
_____________________________________________________ sympy/physics/units/tests/test_quantities.py:test_convert_to ______________________________________________________
Traceback (most recent call last):
  File "/Users/aaronmeurer/Documents/Python/sympy/sympy/sympy/physics/units/tests/test_quantities.py", line 37, in test_convert_to
    assert q.convert_to(m) == 5000*m
AssertionError

=============================================== tests finished: 25 passed, 1 failed, 1 expected to fail, in 0.46 seconds ================================================
DO *NOT* COMMIT!
```

You may have to run a few times to get the failure. It looks like the units module uses global modifications, which IMO is a bad design, but even so, the tests should be written in a way that revert the modifications after the test is run so they don't affect things outside of the test. 

See #21799. 

CC @Upabjojr @schymans
