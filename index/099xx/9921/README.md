# 9921: boolalg.py:to_cnf: Extremely Slow for small expressions, what is this function's expected performance?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9921](https://github.com/sympy/sympy/issues/9921) |
| **State** | open |
| **Labels** | `Performance`, `logic` |
| **Opened** | 2015-09-17 |
| **Updated** | 2021-10-31 |

## Body

I have created a sample test that runs to_cnf with a growing expression size, very quickly this function takes >10 hours to evaluate.  Most of the time is spent in while loop of boolalg.py:1455.  I also have an expression that ran for over 50 hours before a stopped it, it was still only in the truthtable building loop on boolalg.py:1514.
- Is there easy performance gains that can be done to improve this function?
- Is there any changes I can make on the client code to improve the run time?
- Also the step 4 expression had a Add(10, 24) subexpression that I thought would get collapsed to 34 in a simplification step, did I misunderstand that?

A related issue I found was: https://github.com/sympy/sympy/issues/9714 which seems to at least document that to_cnf can be slow.

``` Python
 from sympy import S
from sympy.logic import boolalg
from sympy import srepr
import unittest
import inspect
import os
import time

class CNF_Performance(unittest.TestCase):

    def test_sympy_cnf_perf(self):

        # Step 1
        sympy_exp = S("""Equality(Symbol("A"), Symbol("'dev_i_p'"))""")
        print("Step 1 Expression:\n\t", srepr(sympy_exp))
        start = time.time()
        cnf_exp = boolalg.to_cnf(sympy_exp, simplify=True)
        end = time.time()
        print("Step 1 Result: \n\t", str(cnf_exp))
        print("Step 1 Took: %d seconds" % (end - start))
        print("\n")

        # Step 2
        sympy_exp = S("""And(\
            Equality(Symbol("A"), Symbol("'dev_i_p'")),\
            Or(Equality(Symbol("B"), Symbol("'a_r'")), Equality(Symbol("B"), Symbol("'a'"))))""")
        print("Step 2 Expression:\n\t", srepr(sympy_exp))
        start = time.time()
        cnf_exp = boolalg.to_cnf(sympy_exp, simplify=True)
        end = time.time()
        print("Step 2 Result: \n\t", str(cnf_exp))
        print("Step 2 Took: %d seconds" % (end - start))
        print("\n")

        # Step 3
        sympy_exp = S("""And(\
            Equality(Symbol("A"), Symbol("'dev_i_p'")),\
            GreaterThan(Symbol("C"), Symbol('1')),\
            LessThan(Symbol("C"), Symbol('15')),\
            Or(Equality(Symbol("B"), Symbol("'a_r'")), Equality(Symbol("B"), Symbol("'a'"))))""")
        print("Step 3 Expression:\n\t", srepr(sympy_exp))
        start = time.time()
        cnf_exp = boolalg.to_cnf(sympy_exp, simplify=True)
        end = time.time()
        print("Step 3 Result: \n\t", str(cnf_exp))
        print("Step 3 Took: %d seconds" % (end - start))
        print("\n")

        # Step 4
        sympy_exp = S("""And(\
            Equality(Symbol("A"), Symbol("'dev_i_p'")),\
            GreaterThan(Symbol("D"), Symbol('24')),\
            GreaterThan(Symbol("C"), Symbol('1')),\
            LessThan(Symbol("C"), Symbol('15')),\
            StrictLessThan(Symbol("D"), Add(Symbol('10'), Symbol('24'))),\
            Or(Equality(Symbol("B"), Symbol("'a_r'")), Equality(Symbol("B"), Symbol("'a'"))))""")
        print("Step 4 Expression:\n\t", srepr(sympy_exp))
        start = time.time()
        cnf_exp = boolalg.to_cnf(sympy_exp, simplify=True)
        end = time.time()
        print("Step 4 Result: \n\t", str(cnf_exp))
        print("Step 4 Took: %d seconds" % (end - start))
        print("\n")

        # Step 5a
        sympy_exp = S("""And(\
            Equality(Symbol("A"), Symbol("'dev_i_p'")),\
            GreaterThan(Symbol("D"), Symbol('24')), \
            GreaterThan(Symbol("C"), Symbol('1')), \
            LessThan(Symbol("C"), Symbol('15')), \
            StrictLessThan(Symbol("D"), Add(Symbol('10'), Symbol('24'))),\
            Or(Equality(Symbol("B"), Symbol("'a_r'")), Equality(Symbol("B"), Symbol("'a'"))),\
            Or(Equality(Symbol("E"), Symbol("'l_b'")), Equality(Symbol("E"), Symbol("'l_c'"))))""")
        print("Step 5a Expression:\n\t", srepr(sympy_exp))
        start = time.time()
        cnf_exp = boolalg.to_cnf(sympy_exp, simplify=True)
        end = time.time()
        print("Step 5a Result: \n\t", str(cnf_exp))
        print("Step 5a Took: %d seconds" % (end - start))
        print("\n")

        # Step 5b
        sympy_exp = S("""And(\
            Equality(Symbol("A"), Symbol("'dev_i_p'")),\
            GreaterThan(Symbol("D"), Symbol('24')),\
            GreaterThan(Symbol("C"), Symbol('1')),\
            LessThan(Symbol("C"), Symbol('15')),\
            StrictLessThan(Symbol("D"), Add(Symbol('10'), Symbol('24'))),\
            Or(Equality(Symbol("B"), Symbol("'a_r'")), Equality(Symbol("B"), Symbol("'a'"))),\
            Or(Equality(Symbol("E"), Symbol("'l_b'")), Equality(Symbol("E"), Symbol("'l_c'")), Equality(Symbol("E"), Symbol("'l_p'")))) """)
        print("Step 5b Expression:\n\t", srepr(sympy_exp))
        start = time.time()
        cnf_exp = boolalg.to_cnf(sympy_exp, simplify=True)
        end = time.time()
        print("Step 5b Result: \n\t", str(cnf_exp))
        print("Step 5b Took: %d seconds" % (end - start))
        print("\n")

        # Step 5
        sympy_exp = S("""And(Equality(Symbol("A"), Symbol("'dev_i_p'")), GreaterThan(Symbol("D"), Symbol('24')), GreaterThan(Symbol("C"), Symbol('1')), LessThan(Symbol("C"), Symbol('15')), StrictLessThan(Symbol("D"), Add(Symbol('10'), Symbol('24'))),Or(Equality(Symbol("B"), Symbol("'a_r'")), Equality(Symbol("B"), Symbol("'a'"))), Or(Equality(Symbol("E"), Symbol("'l_b'")), Equality(Symbol("E"), Symbol("'l_c'")), Equality(Symbol("E"), Symbol("'l_p'")), Equality(Symbol("E"), Symbol("'l_pk'"))))""")
        print("Step 5 Expression:\n\t", srepr(sympy_exp))
        start = time.time()
        cnf_exp = boolalg.to_cnf(sympy_exp, simplify=True)
        end = time.time()
        print("Step 5 Result: \n\t", str(cnf_exp))
        print("Step 5 Took: %d seconds" % (end - start))
        print("\n")

        # Step 6
        sympy_exp = S("""And(Equality(Symbol("A"), Symbol("'dev_i_p'")), Equality(Symbol("F"), Symbol("'b_23'")), GreaterThan(Symbol("D"), Symbol('24')), GreaterThan(Symbol("C"), Symbol('1')), LessThan(Symbol("C"), Symbol('15')), StrictLessThan(Symbol("D"), Add(Symbol('10'), Symbol('24'))), Or(Equality(Symbol("B"), Symbol("'a_r'")), Equality(Symbol("B"), Symbol("'a'"))), Or(Equality(Symbol("E"), Symbol("'l_b'")), Equality(Symbol("E"), Symbol("'l_c'")), Equality(Symbol("E"), Symbol("'l_p'")), Equality(Symbol("E"), Symbol("'l_pk'"))))""")
        print("Step 6 Expression:\n\t", srepr(sympy_exp))
        start = time.time()
        cnf_exp = boolalg.to_cnf(sympy_exp, simplify=True)
        end = time.time()
        print("Step 6 Result: \n\t", str(cnf_exp))
        print("Step 6 Took: %d seconds" % (end - start))
        print("\n")

        # Final (to_cnf commented out, as it step above took over 10hours)
        sympy_exp = S("""And(Equality(Symbol("A"), Symbol("'dev_i_p'")), Equality(Symbol("F"), Symbol("'b_23'")), Equality(Symbol("G"), Symbol("H")), GreaterThan(Symbol("D"), Symbol('24')), GreaterThan(Symbol("C"), Symbol('1')), LessThan(Symbol("C"), Symbol('15')), StrictLessThan(Symbol("D"), Add(Symbol('10'), Symbol('24'))), Or(Equality(Symbol("B"), Symbol("'a_r'")), Equality(Symbol("B"), Symbol("'a'"))), Or(Equality(Symbol("E"), Symbol("'l_b'")), Equality(Symbol("E"), Symbol("'l_c'")), Equality(Symbol("E"), Symbol("'l_p'")), Equality(Symbol("E"), Symbol("'l_pk'"))))""")
        print("Step 6 Expression:\n\t", srepr(sympy_exp))
        start = time.time()
        #cnf_exp = boolalg.to_cnf(sympy_exp, simplify=True)
        end = time.time()
        print("Step 6 Result: \n\t", str(cnf_exp))
        print("Step 6 Took: %d seconds" % (end - start))
        print("\n")



# --------------------------------------------------------------------------------------------------
if __name__ == '__main__':
    # The print is not really necessary. It helps making sure we always know what we ran in the IDE.
    print('main: {file}'.format(file=os.path.basename(inspect.getfile(inspect.currentframe()))))
    unittest.main()
```

