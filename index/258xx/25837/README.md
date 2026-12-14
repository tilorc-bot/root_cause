# 25837: sympy-1.12 fails tests with python-3.12

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25837](https://github.com/sympy/sympy/issues/25837) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-10-28 |
| **Updated** | 2023-10-29 |

## Body

```
============================= test process starts ==============================
<skipped>
sympy/core/tests/test_args.py[981] E..s..s..sss.................................
............................................sss............s................s...
.....s.ss....s...............s..........................ss...........sss.....s.s
........................ss......................................................
..............................................................s.................
...............s...sss............s......s...sss..............sss...............
...............s......s.....................ss..s............s..................
......s....s..s....s.............s.s.............ss........s....................
................s...............................................................
..........................s...............................................s..s..
.s...................................s....s.s......s....s.....s..............s..
.s................s...s...s........s................s...........................
........................................................                  [FAIL]
<skipped>
sympy/core/tests/test_sympify.py[54] ...........f.....E.......E.................
f...E..E..E                                                               [FAIL]
<skipped>
sympy/logic/tests/test_boolalg.py[82] ...E......................................
....f..................w................                                  [FAIL]
<skipped>
sympy/parsing/tests/test_ast_parser.py[1] E                               [FAIL]
<skipped>
sympy/parsing/tests/test_implicit_multiplication_application.py[6] ....E. [FAIL]
<skipped>
sympy/parsing/tests/test_sympy_parser.py[29] E.E........EEEE......E....... 
                                                                          [FAIL]
<skipped>
sympy/polys/tests/test_polytools.py[161] .......................................
................................................................................
............E.............................                                [FAIL]
<skipped>
sympy/printing/pretty/tests/test_pretty.py[151] ................................
...............................................................................E
.E.....................................                                   [FAIL]
<skipped>
sympy/printing/tests/test_latex.py[168] .........f..............................
............................................................................f...
...E....E.......................................                          [FAIL]
<skipped>
sympy/printing/tests/test_repr.py[46] .E.....................E..................
....                                                                      [FAIL]
<skipped>
sympy/printing/tests/test_str.py[108] ..........................................
...........................................................E......        [FAIL]
<skipped>
sympy/solvers/tests/test_solvers.py[143] ........................f....w.........
......f.wwf...w........................fw.f..............wE..ww..w..........w...
........................                                                  [FAIL]
<skipped>
 tests finished: 10372 passed, 320 skipped, 323 expected to fail, 
7 expected to fail but passed, 25 exceptions, in 3961.08 seconds 
DO *NOT* COMMIT!
============================= test process starts ==============================
<skipped>
sympy/core/sympify.py[4] ..F.                                             [FAIL]
<skipped>
sympy/parsing/sympy_parser.py[8] .F......                                 [FAIL]
```
Full log attached
[sympy.log](https://github.com/sympy/sympy/files/13195484/sympy.log)

