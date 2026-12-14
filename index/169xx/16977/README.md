# 16977: Test failures in Python 3.8 beta

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16977](https://github.com/sympy/sympy/issues/16977) |
| **State** | open |
| **Labels** | `Uncategorised` |
| **Opened** | 2019-06-06 |
| **Updated** | 2019-06-18 |

## Body

In addition to the syntax warnings (https://github.com/sympy/sympy/issues/16973), there are some test failures in the Python 3.8 beta. I did not investigate them.

```
__________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_print_intervals ___________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 961, in test_print_intervals
    assert mpp.doprint(Interval(0, a)) == \
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
_____________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_print_Abs ______________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1000, in test_print_Abs
    assert mpp.doprint(Abs(x)) == \
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
_________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_print_Determinant __________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1007, in test_print_Determinant
    assert mpp.doprint(Determinant(Matrix([[1, 2], [3, 4]]))) == \
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
__________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_mat_delim_print ___________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1073, in test_mat_delim_print
    assert mathml(expr, printer='presentation', mat_delim='[') == \
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_print_set_frozenset _________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1123, in test_print_set_frozenset
    assert mpp.doprint(f) == \
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
__________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_print_FiniteSet ___________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1132, in test_print_FiniteSet
    assert mpp.doprint(f1) == \
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
____________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_print_SetOp _____________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1148, in test_print_SetOp
    assert mpp.doprint(Union(f1, f2, evaluate=False)) == \
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
____________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_print_floor _____________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1251, in test_print_floor
    assert mathml(expr, printer='presentation') == \
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
___________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_print_ceiling ____________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1257, in test_print_ceiling
    assert mathml(expr, printer='presentation') == \
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
_________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_print_AccumBounds __________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1281, in test_print_AccumBounds
    assert mpp.doprint(AccumBounds(0, 1)) == '<mfenced close="&#10217;" open="&#10216;"><mn>0</mn><mn>1</mn></mfenced>'
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
____________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_mathml_Range ____________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1318, in test_mathml_Range
    assert mpp.doprint(Range(1, 51)) == \
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
________________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_print_MatrixElement _________________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1449, in test_print_MatrixElement
    assert mathml(A[0,0],printer = 'presentation') == \
AssertionError
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
_____________________________________________________________________________ sympy/printing/tests/test_mathml.py:test_mathml_SingularityFunction _____________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/python/sympy/sympy/sympy/printing/tests/test_mathml.py", line 1674, in test_mathml_SingularityFunction
    assert mathml(SingularityFunction(x, 4, 5), printer='presentation') == \
AssertionError
```

Also some doctests and examples fail with

```
_____________________________________________________________________ /home/aaronmeurer/Documents/python/sympy/sympy/examples/advanced/pyglet_plotting.py _____________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/cpython/Lib/doctest.py", line 208, in _normalize_module
    return __import__(module, globals(), locals(), ["*"])
  File "/home/aaronmeurer/Documents/python/sympy/sympy/examples/advanced/pyglet_plotting.py", line 14, in <module>
    from time import sleep, clock
ImportError: cannot import name 'clock' from 'time' (unknown location)
_______________________________________________________________________________________________________________________________________________________________________________________________________________________________
________________________________________________________________________ /home/aaronmeurer/Documents/python/sympy/sympy/examples/advanced/pidigits.py _________________________________________________________________________
Traceback (most recent call last):
  File "/home/aaronmeurer/Documents/cpython/Lib/doctest.py", line 208, in _normalize_module
    return __import__(module, globals(), locals(), ["*"])
  File "/home/aaronmeurer/Documents/python/sympy/sympy/examples/advanced/pidigits.py", line 12, in <module>
    from time import clock
ImportError: cannot import name 'clock' from 'time' (unknown location)
```

```
Traceback (most recent call last):
  File "examples/all.py", line 167, in run_example
    mod = load_example_module(example)
  File "examples/all.py", line 119, in load_example_module
    mod = __import__(example)
  File "examples/all.py", line 110, in __import__
    return imp.load_module(module_name, fp, pathname, description)
  File "/home/aaronmeurer/Documents/cpython/Lib/imp.py", line 234, in load_module
    return load_source(name, filename, file)
  File "/home/aaronmeurer/Documents/cpython/Lib/imp.py", line 171, in load_source
    module = _load(spec)
  File "<frozen importlib._bootstrap>", line 702, in _load
  File "<frozen importlib._bootstrap>", line 671, in _load_unlocked
  File "<frozen importlib._bootstrap_external>", line 778, in exec_module
  File "<frozen importlib._bootstrap>", line 219, in _call_with_frames_removed
  File "examples/advanced/pidigits.py", line 12, in <module>
    from time import clock
ImportError: cannot import name 'clock' from 'time' (unknown location)
```

The clock thing might be related to the fact that I'm running Python from a git build. 
