# 16015: Fix failing checkodesol examples

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16015](https://github.com/sympy/sympy/issues/16015) |
| **State** | open |
| **Labels** | `solvers.dsolve` |
| **Opened** | 2019-02-17 |
| **Updated** | 2020-03-05 |

## Body

We need to figure out the cases in the ODE tests where checkodesol doesn't work.

The tests in the ode module use `checkodesol` to check that the tested results are correct. So most tests there are of the form
```python
eq = f(x).diff(x)-x
sol = Eq(f(x), x**2/2 + C1)
assert dsolve(eq, f(x)) == sol
assert checkodesol(eq, sol) == (True, 0)
```

The idea is that dsolve should give the solution of the ODE and checkodesol should verify that solution. So if everything is good then both those asserts will work. You can see examples here:
[https://github.com/sympy/sympy/blob/c6726a1e221d437bb2f56a86df75b9b7fab2bf06/sympy/solvers/tests/test_ode.py#L3106](https://github.com/sympy/sympy/blob/c6726a1e221d437bb2f56a86df75b9b7fab2bf06/sympy/solvers/tests/test_ode.py#L3106)

However checkodesol doesn't always work. In #15957 checkodesol was improved to work in more cases and added to most tests in test_ode.py. There are a number of cases where it still didn't work which are now marked as FIXME in the tests e.g.:
[https://github.com/sympy/sympy/blob/c6726a1e221d437bb2f56a86df75b9b7fab2bf06/sympy/solvers/tests/test_ode.py#L1778](https://github.com/sympy/sympy/blob/c6726a1e221d437bb2f56a86df75b9b7fab2bf06/sympy/solvers/tests/test_ode.py#L1778)
I listed a summary of these cases in this comment:
[https://github.com/sympy/sympy/pull/15957#issuecomment-464242152](https://github.com/sympy/sympy/pull/15957#issuecomment-464242152)

What is needed now is to go through each case and try to work out whether the tested solution is correct or not. If the solution is correct then the fact that checkodesol doesn't work is a bug in checkodesol. If the tested solution is incorrect then it is a bug in dsolve for returning an incorrect solution.
