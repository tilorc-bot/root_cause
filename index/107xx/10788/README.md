# 10788: Pickling test is failing on Ubuntu 15.10

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10788](https://github.com/sympy/sympy/issues/10788) |
| **State** | open |
| **Labels** | `Testing`, `utilities` |
| **Opened** | 2016-03-11 |
| **Updated** | 2019-03-19 |

## Body

```
moorepants@garuda:sympy(cython-windows)$ bin/test sympy/utilities/
=============================================================================================== test process starts ================================================================================================
executable:         /home/moorepants/miniconda3/bin/python  (3.5.1-final-0) [CPython]
architecture:       64-bit
cache:              yes
ground types:       python 
random seed:        8049456
hash randomization: on (PYTHONHASHSEED=1301896289)

sympy/utilities/tests/test_autowrap.py[8] ........                                                                                                                                                              [OK]
sympy/utilities/tests/test_code_quality.py[6] ......                                                                                                                                                            [OK]
sympy/utilities/tests/test_codegen.py[51] ...................................................                                                                                                                   [OK]
sympy/utilities/tests/test_codegen_julia.py[32] .....f.......f..................                                                                                                                                [OK]
sympy/utilities/tests/test_codegen_octave.py[32] .....f.......f..................                                                                                                                               [OK]
sympy/utilities/tests/test_decorator.py[3] ...                                                                                                                                                                  [OK]
sympy/utilities/tests/test_enumerative.py[4] ...w                                                                                                                                                               [OK]
sympy/utilities/tests/test_iterables.py[36] ....................................                                                                                                                                [OK]
sympy/utilities/tests/test_lambdify.py[52] ....................................................                                                                                                                 [OK]
sympy/utilities/tests/test_misc.py[2] ..                                                                                                                                                                        [OK]
sympy/utilities/tests/test_module_imports.py[1] f                                                                                                                                                               [OK]
sympy/utilities/tests/test_pickling.py[38] ........f..E.......ff..f..........ff..                                                                                                                             [FAIL]
sympy/utilities/tests/test_pytest.py[7] .......                                                                                                                                                                 [OK]
sympy/utilities/tests/test_source.py[2] ..                                                                                                                                                                      [OK]
sympy/utilities/tests/test_timeutils.py[1] .                                                                                                                                                                    [OK]

____________________________________________________________________________________________________________________________________________________________________________________________________________________
______________________________________________________________________________ sympy/utilities/tests/test_pickling.py:test_Singletons ______________________________________________________________________________
  File "/home/moorepants/src/sympy/sympy/utilities/tests/test_pickling.py", line 162, in test_Singletons
    S.EmptySet, S.IdentityFunction):
  File "/home/moorepants/src/sympy/sympy/core/singleton.py", line 45, in __getattr__
    name, self))
AttributeError: Attribute 'EmptySet' was not installed on SymPy registry S

============================================================ tests finished: 262 passed, 1 skipped, 11 expected to fail, 1 exceptions, in 8.56 seconds =============================================================
DO *NOT* COMMIT!
```

