# 15097: dsolve: untested code in `_linear_2eq_order2_type10`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15097](https://github.com/sympy/sympy/issues/15097) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2018-08-15 |
| **Updated** | 2021-05-20 |

## Body

All SymPy code should be tested.  But I don't think this block is.

It would be nice to figure out what sort of problem it solves and design a test case that exercises this code path.  Then implement that test in `test_ode.py`.

Background needed: basic knowledge of ODEs, patience to study the dsolve code.

If you do this, *please do not* just take whatever `dsolve` says the answer is as a test case.  Instead, check by hand, or with another CAS, or both.  There are (or at least have been) too many bugs and sloppy tests in the in ODE code.
