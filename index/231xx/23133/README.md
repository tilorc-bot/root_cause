# 23133: lambdifying an Integral fails if numpy is installed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23133](https://github.com/sympy/sympy/issues/23133) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2022-02-20 |
| **Updated** | 2022-02-20 |

## Body

These two tests pass if numpy is not installed and also pass if both numpy and scipy are installed but fail if numpy is installed and scipy is not:
https://github.com/sympy/sympy/blob/dfef951e777dba36ad75162c8dc9402b228d11ed/sympy/utilities/tests/test_lambdify.py#L336-L348
```console
$ pip install numpy
$ pip uninstall scipy
$ bin/test sympy/utilities/tests/test_lambdify.py 
======================================== test process starts ========================================
executable:         /home/oscar/current/sympy/sympy.git/38venv/bin/python  (3.8.9-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       gmpy 2.1.2
numpy:              1.21.3
random seed:        7833176
hash randomization: on (PYTHONHASHSEED=1558188631)

sympy/utilities/tests/test_lambdify.py[116] ..................s.../home/oscar/current/sympy/sympy.git/38venv/lib/python3.8/site-packages/numexpr/expressions.py:189: RuntimeWarning: invalid value encountered in log
  return ConstantNode(func(*[x.value for x in args]))
.....EE.............s........ssssss
ssss..........................ss.....s.ss..s...ss.ss.ssss..                                    [FAIL]

_____________________________________________________________________________________________________
_______________________ sympy/utilities/tests/test_lambdify.py:test_integral ________________________
Traceback (most recent call last):
  File "/home/oscar/current/sympy/sympy.git/sympy/utilities/lambdify.py", line 884, in lambdify
    exec(ln, {}, namespace)
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'scipy'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/oscar/current/sympy/sympy.git/sympy/utilities/tests/test_lambdify.py", line 338, in test_integral
    l = lambdify(y, Integral(f(x), (x, y, oo)))
  File "/home/oscar/current/sympy/sympy.git/sympy/utilities/lambdify.py", line 890, in lambdify
    exec(ln, {}, namespace)
  File "<string>", line 1, in <module>
NameError: name 'scipy' is not defined
_____________________________________________________________________________________________________
____________________ sympy/utilities/tests/test_lambdify.py:test_double_integral ____________________
Traceback (most recent call last):
  File "/home/oscar/current/sympy/sympy.git/sympy/utilities/lambdify.py", line 884, in lambdify
    exec(ln, {}, namespace)
  File "<string>", line 1, in <module>
ModuleNotFoundError: No module named 'scipy'

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/home/oscar/current/sympy/sympy.git/sympy/utilities/tests/test_lambdify.py", line 346, in test_double_integral
    l = lambdify([z], i)
  File "/home/oscar/current/sympy/sympy.git/sympy/utilities/lambdify.py", line 890, in lambdify
    exec(ln, {}, namespace)
  File "<string>", line 1, in <module>
NameError: name 'scipy' is not defined

=============== tests finished: 88 passed, 26 skipped, 2 exceptions, in 2.57 seconds ================
DO *NOT* COMMIT!
```
I think that when numpy is not installed mpmath is used. When numpy is installed it seems that it tries to use scipy but that will obviously fail if scipy is not also installed.
