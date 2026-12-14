# 4307: improve bin/test to execute tests with decorators

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4307](https://github.com/sympy/sympy/issues/4307) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2008-11-19 |
| **Updated** | 2021-11-19 |

## Body

bc.. ondra@fuji:~/repos/sympy$ bin/test sympy/mpmath/tests/test_linalg.py -k
precision
# ============================= test process starts

executable:   /usr/bin/python  (2.5.2-final-0)

sympy/mpmath/tests/test_linalg.py[0]  
 [OK]
# =================== tests finished: 0 passed in 0.02 seconds

ondra@fuji:~/repos/sympy$ py.test sympy/mpmath/tests/test_linalg.py -k
precision 
# ============================= test process starts

executable:   /usr/bin/python  (2.5.2-final-0)
using py lib: /usr/lib/python2.5/site-packages/py <rev unknown>

sympy/mpmath/tests/test_linalg.py[11] .ssssssssss

__________________________ reasons for skipped tests

---

Skipped in /usr/lib/python2.5/site-packages/py/test/collect.py:184
reason: Skipped: "test not selected by keyword 'precision'"
# ============= tests finished: 1 passed, 10 skipped in 0.14 seconds

This is because the test is declared with:

@extradps(50)
def test_precision():
    A = randmatrix(10, 10)
    assert mnorm_1(inverse(inverse(A)) - A) < 1.e-45

so the test looks like its name is extradps. 

Is there some way to retreive the name of the function from the decorator
wrapper on the fly?

p. Original issue for "#4307":https://github.com/sympy/sympy/issues/4307: "http://code.google.com/p/sympy/issues/detail?id=1208":http://code.google.com/p/sympy/issues/detail?id=1208

p. Original author: "https://code.google.com/u/104039945248245758823/":https://code.google.com/u/104039945248245758823/

