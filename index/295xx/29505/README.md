# 29505: lra_theory: Implement more preprocessing steps

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29505](https://github.com/sympy/sympy/issues/29505) |
| **State** | open |
| **Labels** | `logic.algorithms` |
| **Opened** | 2026-03-23 |
| **Updated** | 2026-03-27 |

## Body

Currently the following test raises an exception in master. https://github.com/sympy/sympy/pull/29463 successfully fixes the bug causing that exception to be raised. However, fixing that bug leads to a new bug where the test runs for an explosively increasing amount of time with respect to the maximum value of i in the for loop. Currently in the test bellow i is set to 16 because that seems to be the maximum value where the test sometimes finishes in a reasonable amount of time. There's a lot of nondeterminism with the sat solver so if you run the test multiple times the amount of time it takes varies wildly. 

I suspect that the way to fix this performance issue would be to implement one of the preprocessing steps described in the paper "A Fast Linear-Arithmetic Solver for DPLL(T)". Here's a link to it: https://link.springer.com/chapter/10.1007/11817963_11. See section three "preprocessing" of the paper. When it says "This is done by Gaussian elimination" that is what I'm referring to.

Essentially, the set of constraints created in the for loop below are all equivalent to each other because they're all linearly dependent on each other. If we were to add a Gaussian elimination step, the algorithm would be able to get rid of all of the redundant constraints.

After fixing this issue, there may be lots of room for further optimizations. Also, it could be good to implement features in the sat solver to reduce nondeterminism or to make it raise an exception instead of hanging. 


```python
# test written by Gemini CLI (but modified by me)
def test_satisfiable_lra_redundancy_crash():
    x, y = symbols("x y", real=True)

    # We want a SAT formula that might crash or return False wrongly.
    # True assignment: x >= 1 (p_true_1 is True).
    # But a conflict is forced on another branch.

    a = Q.eq(y, 0)  # branch variable
    p_true_1 = Q.ge(x, 1)

    # Conflict branch:
    p_conf_1 = Q.ge(2 * x, 2)
    p_conf_2 = Q.lt(2 * x, 2)

    phi = (a | p_true_1) & (~a | p_conf_1) & (~a | p_conf_2)

    # for i in range(3, 30):
    for i in range(3, 16):
        p_ge = Q.ge(i * x, i)
        p_lt = Q.lt(i * x, i)
        phi = phi & (p_ge | ~p_ge) & (p_lt | ~p_lt)

    res = satisfiable(phi, use_lra_theory=True)
    assert res is not False
```

Exception raised when run in master:
```python
========================================================= FAILURES =========================================================
__________________________________________ test_satisfiable_lra_redundancy_crash ___________________________________________

    def test_satisfiable_lra_redundancy_crash():
        x, y = symbols("x y", real=True)

        # We want a SAT formula that might crash or return False wrongly.
        # True assignment: x >= 1 (p_true_1 is True).
        # But a conflict is forced on another branch.

        a = Q.eq(y, 0)  # branch variable
        p_true_1 = Q.ge(x, 1)

        # Conflict branch:
        p_conf_1 = Q.ge(2 * x, 2)
        p_conf_2 = Q.lt(2 * x, 2)

        phi = (a | p_true_1) & (~a | p_conf_1) & (~a | p_conf_2)

        # for i in range(3, 30):
        for i in range(3, 16):
            p_ge = Q.ge(i * x, i)
            p_lt = Q.lt(i * x, i)
            phi = phi & (p_ge | ~p_ge) & (p_lt | ~p_lt)

>       res = satisfiable(phi, use_lra_theory=True)
              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

sympy/logic/tests/test_inference.py:143:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
sympy/logic/inference.py:107: in satisfiable
    return dpll_satisfiable(expr, all_models, use_lra_theory=use_lra_theory)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
sympy/logic/algorithms/dpll2.py:62: in dpll_satisfiable
    return next(models)
           ^^^^^^^^^^^^
sympy/logic/algorithms/dpll2.py:244: in _find_model
    while not any(-lit in res[1] for lit in self._current_level.var_settings):
                                            ^^^^^^^^^^^^^^^^^^^
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <sympy.logic.algorithms.dpll2.SATSolver object at 0x10ce0a710>

    @property
    def _current_level(self):
        """The current decision level data structure

        Examples
        ========

        >>> from sympy.logic.algorithms.dpll2 import SATSolver
        >>> l = SATSolver([{1}, {2}], {1, 2}, set())
        >>> next(l._find_model())
        {1: True, 2: True}
        >>> l._current_level.decision
        0
        >>> l._current_level.flipped
        False
        >>> l._current_level.var_settings
        {1, 2}

        """
>       return self.levels[-1]
               ^^^^^^^^^^^^^^^
E       IndexError: list index out of range

sympy/logic/algorithms/dpll2.py:310: IndexError
                                                      DO *NOT* COMMIT!
================================================= short test summary info ==================================================
FAILED sympy/logic/tests/test_inference.py::test_satisfiable_lra_redundancy_crash - IndexError: list index out of range
==================================================== 1 failed in 0.15s =====================================================
```
