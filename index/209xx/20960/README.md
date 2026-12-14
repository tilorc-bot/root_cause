# 20960: Failures during tests in rubi/rubi_tests for 1.7.1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20960](https://github.com/sympy/sympy/issues/20960) |
| **State** | open |
| **Labels** | `Testing` |
| **Opened** | 2021-02-14 |
| **Updated** | 2021-05-16 |

## Body

py.test produces 14 errors on my workstation:
```
===================================================================================================================== test session starts =====================================================================================================================
platform freebsd12 -- Python 3.7.9, pytest-4.5.0, py-1.9.0, pluggy-0.13.1
rootdir: /usr/ports/math/py-sympy/work-py37/sympy-1.7.1
collected 10411 items / 14 errors / 10397 selected                                                                                                                                                                                                            

=========================================================================================================================== ERRORS ============================================================================================================================
_____________________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_1_2.py ______________________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_1_2.py'.
Hint: make sure your test modules/packages have valid Python names.                                                                                                                                                                                            
Traceback:                                                                                                                                                                                                                                                     
sympy/integrals/rubi/rubi_tests/tests/test_1_2.py:18: in <module>                                                                                                                                                                                              
    from sympy.integrals.rubi.rubi import rubi_integrate                                                                                                                                                                                                       
E   ModuleNotFoundError: No module named 'sympy.integrals.rubi.rubi'                                                                                                                                                                                           
_____________________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_1_3.py ______________________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_1_3.py'.
Hint: make sure your test modules/packages have valid Python names.                                                                                                                                                                                            
Traceback:                                                                                                                                                                                                                                                     
sympy/integrals/rubi/rubi_tests/tests/test_1_3.py:12: in <module>                                                                                                                                                                                              
    from sympy.integrals.rubi.rubi import rubi_integrate                                                                                                                                                                                                       
E   ModuleNotFoundError: No module named 'sympy.integrals.rubi.rubi'                                                                                                                                                                                           
_____________________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_1_4.py ______________________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_1_4.py'.
Hint: make sure your test modules/packages have valid Python names.                                                                                                                                                                                            
Traceback:                                                                                                                                                                                                                                                     
sympy/integrals/rubi/rubi_tests/tests/test_1_4.py:12: in <module>                                                                                                                                                                                              
    from sympy.integrals.rubi.rubi import rubi_integrate                                                                                                                                                                                                       
E   ModuleNotFoundError: No module named 'sympy.integrals.rubi.rubi'                                                                                                                                                                                           
_________________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_exponential.py __________________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_exponential.py'.
Hint: make sure your test modules/packages have valid Python names.                                                                                                                                                                                            
Traceback:                                                                                                                                                                                                                                                     
sympy/integrals/rubi/rubi_tests/tests/test_exponential.py:12: in <module>                                                                                                                                                                                      
    from sympy.integrals.rubi.rubi import rubi_integrate                                                                                                                                                                                                       
E   ModuleNotFoundError: No module named 'sympy.integrals.rubi.rubi'                                                                                                                                                                                           
_______________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_hyperbolic_sine.py ________________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_hyperbolic_sine.py'.
Hint: make sure your test modules/packages have valid Python names.                                                                                                                                                                                            
Traceback:                                                                                                                                                                                                                                                     
sympy/integrals/rubi/rubi_tests/tests/test_hyperbolic_sine.py:12: in <module>                                                                                                                                                                                  
    from sympy.integrals.rubi.utility_function import (                                                                                                                                                                                                        
E   ImportError: cannot import name 'sympy_op_factory' from 'sympy.integrals.rubi.utility_function' (/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/utility_function.py)                                                                  
___________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_inverse_hyperbolic_sine.py ____________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_inverse_hyperbolic_sine.py'.
Hint: make sure your test modules/packages have valid Python names.                                                                                                                                                                                            
Traceback:                                                                                                                                                                                                                                                     
sympy/integrals/rubi/rubi_tests/tests/test_inverse_hyperbolic_sine.py:12: in <module>                                                                                                                                                                          
    from sympy.integrals.rubi.utility_function import (                                                                                                                                                                                                        
E   ImportError: cannot import name 'sympy_op_factory' from 'sympy.integrals.rubi.utility_function' (/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/utility_function.py)                                                                  
_________________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_inverse_sine.py _________________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_inverse_sine.py'.
Hint: make sure your test modules/packages have valid Python names.                                                                                                                                                                                            
Traceback:                                                                                                                                                                                                                                                     
sympy/integrals/rubi/rubi_tests/tests/test_inverse_sine.py:12: in <module>                                                                                                                                                                                     
    from sympy.integrals.rubi.utility_function import (                                                                                                                                                                                                        
E   ImportError: cannot import name 'sympy_op_factory' from 'sympy.integrals.rubi.utility_function' (/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/utility_function.py)                                                                  
__________________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_logarithms.py __________________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_logarithms.py'.
Hint: make sure your test modules/packages have valid Python names.                                                                                                                                                                                            
Traceback:                                                                                                                                                                                                                                                     
sympy/integrals/rubi/rubi_tests/tests/test_logarithms.py:12: in <module>                                                                                                                                                                                       
    from sympy.integrals.rubi.rubi import rubi_integrate                                                                                                                                                                                                       
E   ModuleNotFoundError: No module named 'sympy.integrals.rubi.rubi'                                                                                                                                                                                           
____________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_miscellaneous_algebra.py _____________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_miscellaneous_algebra.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
sympy/integrals/rubi/rubi_tests/tests/test_miscellaneous_algebra.py:12: in <module>
    from sympy.integrals.rubi.rubi import rubi_integrate
E   ModuleNotFoundError: No module named 'sympy.integrals.rubi.rubi'
____________________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_secant.py ____________________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_secant.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
sympy/integrals/rubi/rubi_tests/tests/test_secant.py:12: in <module>
    from sympy.integrals.rubi.utility_function import (
E   ImportError: cannot import name 'sympy_op_factory' from 'sympy.integrals.rubi.utility_function' (/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/utility_function.py)
_____________________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_sine.py _____________________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_sine.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
sympy/integrals/rubi/rubi_tests/tests/test_sine.py:12: in <module>
    from sympy.integrals.rubi.utility_function import (
E   ImportError: cannot import name 'sympy_op_factory' from 'sympy.integrals.rubi.utility_function' (/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/utility_function.py)
______________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_special_functions.py _______________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_special_functions.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
sympy/integrals/rubi/rubi_tests/tests/test_special_functions.py:128: in <module>
    from sympy.integrals.rubi.rubi import rubi_integrate
E   ModuleNotFoundError: No module named 'sympy.integrals.rubi.rubi'
___________________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_tangent.py ____________________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_tangent.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
sympy/integrals/rubi/rubi_tests/tests/test_tangent.py:12: in <module>
    from sympy.integrals.rubi.utility_function import (
E   ImportError: cannot import name 'sympy_op_factory' from 'sympy.integrals.rubi.utility_function' (/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/utility_function.py)
__________________________________________________________________________________________ ERROR collecting sympy/integrals/rubi/rubi_tests/tests/test_trinomials.py __________________________________________________________________________________________
ImportError while importing test module '/usr/ports/math/py-sympy/work-py37/sympy-1.7.1/sympy/integrals/rubi/rubi_tests/tests/test_trinomials.py'.
Hint: make sure your test modules/packages have valid Python names.
Traceback:
sympy/integrals/rubi/rubi_tests/tests/test_trinomials.py:12: in <module>
    from sympy.integrals.rubi.rubi import rubi_integrate
E   ModuleNotFoundError: No module named 'sympy.integrals.rubi.rubi'
====================================================================================================================== warnings summary =======================================================================================================================
/usr/local/lib/python3.7/site-packages/_pytest/mark/structures.py:324
  /usr/local/lib/python3.7/site-packages/_pytest/mark/structures.py:324: PytestUnknownMarkWarning: Unknown pytest.mark.slow - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/latest/mark.html
    PytestUnknownMarkWarning,

/usr/local/lib/python3.7/site-packages/_pytest/mark/structures.py:324
  /usr/local/lib/python3.7/site-packages/_pytest/mark/structures.py:324: PytestUnknownMarkWarning: Unknown pytest.mark.nocache_fail - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/latest/mark.html
    PytestUnknownMarkWarning,

-- Docs: https://docs.pytest.org/en/latest/warnings.html
                                                                                                                       DO *NOT* COMMIT!                                                                                                                       
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!! Interrupted: 14 errors during collection !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
=========================================================================================================== 2 warnings, 14 error in 851.03 seconds ============================================================================================================
```
