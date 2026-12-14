# 15497: Parametrised tests like in pytest

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15497](https://github.com/sympy/sympy/issues/15497) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2018-11-15 |
| **Updated** | 2019-01-30 |

## Body

It doesn't look as if sympy's test module has a way to do parametrised tests like pytest does. These could be very useful in e.g. the `test_ode.py` which has many repetitive but not always consistent tests.

With `pytest` it works like this:
```python
# test_solve.py

from sympy import solve, Symbol
from pytest import mark
parametrize = mark.parametrize

x = Symbol('x')

eqns = {
    'linear': (x-1, [1]),
    'quadratic': (x**2 - x, [0, 1]),
    'cubic': (x**3, [1])
}

@parametrize('eqname', eqns.keys())
def test_solve(eqname):
    eq, sol = eqns[eqname]
    assert solve(eq) == sol
```

Then each case becomes a separate test:
```console
$ pytest solve_test.py
========================================== test session starts ==========================================
platform linux -- Python 3.6.2, pytest-4.0.0, py-1.7.0, pluggy-0.8.0
rootdir: /space/enojb/current/sympy/sympy, inifile:
collected 3 items                                                                                       

solve_test.py ..F                                                                                 [100%]

=============================================== FAILURES ================================================
___________________________________________ test_solve[cubic] ___________________________________________

eqname = 'cubic'

    @parametrize('eqname', eqns.keys())
    def test_solve(eqname):
        eq, sol = eqns[eqname]
>       assert solve(eq) == sol
E       assert [0] == [1]
E         At index 0 diff: 0 != 1
E         Use -v to get the full diff

solve_test.py:16: AssertionError
================================== 1 failed, 2 passed in 0.48 seconds ===================================
```

You can the easily re-run only the failed test with
```console
$ pytest solve_test.py -k 'solve[cubic]'
========================================== test session starts ==========================================
platform linux -- Python 3.6.2, pytest-4.0.0, py-1.7.0, pluggy-0.8.0
rootdir: /space/enojb/current/sympy/sympy, inifile:
collected 3 items / 2 deselected                                                                        

solve_test.py F                                                                                   [100%]

=============================================== FAILURES ================================================
___________________________________________ test_solve[cubic] ___________________________________________

eqname = 'cubic'

    @parametrize('eqname', eqns.keys())
    def test_solve(eqname):
        eq, sol = eqns[eqname]
>       assert solve(eq) == sol
E       assert [0] == [1]
E         At index 0 diff: 0 != 1
E         Use -v to get the full diff

solve_test.py:16: AssertionError
================================ 1 failed, 2 deselected in 0.46 seconds =================================
```

This looks like something that would be very useful in sympy but doesn't seem to be implemented. On the hand it seems like maybe the best way to get this would just be to use pytest.
