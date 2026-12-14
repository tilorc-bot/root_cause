# 15487: Spurious failure at sympy/solvers/tests/test_solvers.py:test_high_order_multivariate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15487](https://github.com/sympy/sympy/issues/15487) |
| **State** | open |
| **Labels** | `Performance`, `Testing` |
| **Opened** | 2018-11-12 |
| **Updated** | 2019-03-15 |

## Body

The test `sympy/solvers/tests/test_solvers.py:test_high_order_multivariate` fails sometimes.

~~This probably affects Python 3.4 only~~. It affects multiple Python versions.

```
Testing SYMPY, split 4/4
============================= test process starts ==============================
executable:         /home/travis/virtualenv/python3.4.6/bin/python  (3.4.6-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       python 
numpy:              None
random seed:        87621881
hash randomization: on (PYTHONHASHSEED=4002665303)
split:              4/4
```

```
sympy/solvers/tests/test_solvers.py[104] ......fffwwww..........................
...............................................T.................         [FAIL]
```

```
________________________________________________________________________________
_______ sympy/solvers/tests/test_solvers.py:test_high_order_multivariate _______
Traceback (most recent call last):
  File "/home/travis/virtualenv/python3.4.6/lib/python3.4/site-packages/sympy-1.4.dev0-py3.4.egg/sympy/core/evalf.py", line 1306, in evalf
    rf = evalf_table[x.func]
KeyError: <class 'sympy.polys.rootoftools.ComplexRootOf'>
```
