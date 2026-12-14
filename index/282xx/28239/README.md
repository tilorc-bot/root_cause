# 28239: SymPy free threading support

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28239](https://github.com/sympy/sympy/issues/28239) |
| **State** | open |
| **Labels** | `multithreading` |
| **Opened** | 2025-07-12 |
| **Updated** | 2025-12-15 |

## Body

A lot of parts of SymPy are not thread safe and will have issues with free threaded Python.

One way we can check for such issues is with the `pytest-run-parallel` plugin, which runs each test multiple times in parallel. https://github.com/Quansight-Labs/pytest-run-parallel This should work with any version of Python. 

Here is a selection of the test failures with that plugin with Python 3.14t. I had to keyboard interrupt at `sympy/concrete/tests/test_sums_products.py::test_evalf_slow_series` because it was hanging. But already these failures are concerning, with may tests indicating functions giving wrong answers:

```
PARALLEL FAILED sympy/assumptions/tests/test_assumptions_2.py::test_global - KeyError: x > 0
PARALLEL FAILED sympy/assumptions/tests/test_context.py::test_assuming - assert not True
PARALLEL FAILED sympy/assumptions/tests/test_context.py::test_assuming_nested - assert not True
PARALLEL FAILED sympy/assumptions/tests/test_context.py::test_finally - assert not True
PARALLEL FAILED sympy/assumptions/tests/test_context.py::test_remove_safe - KeyError: Q.integer(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_bounded - assert False is None
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_unbounded - ValueError: inconsistent assumptions Q.finite(y) & Q.infinite(x) & ~Q.zero(y)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_issue_27447 - ValueError: inconsistent assumptions Q.finite(y) & ~Q.finite(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_commutative - ValueError: inconsistent assumptions ~Q.commutative(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_complex - assert True is None
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_even_query - ValueError: inconsistent assumptions ~Q.integer(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_extended_real - ValueError: inconsistent assumptions Q.positive_infinite(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_rational - ValueError: inconsistent assumptions Q.irrational(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_hermitian - assert True is None
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_imaginary - assert False is None
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_integer - assert True is None
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_negative - ValueError: inconsistent assumptions ~Q.real(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_odd_query - ValueError: inconsistent assumptions ~Q.integer(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_prime - ValueError: inconsistent assumptions ~Q.integer(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_positive - ValueError: inconsistent assumptions Q.imaginary(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_nonpositive - ValueError: inconsistent assumptions Q.imaginary(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_nonnegative - ValueError: inconsistent assumptions Q.imaginary(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_real_basic - assert True is None
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_real_pow - ValueError: inconsistent assumptions Q.imaginary(x) & Q.imaginary(y)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_real_functions - assert True is None
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_algebraic - assert True is None
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_global - assert True is None
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_custom_context - assert True is None
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_composite_proposition - assert False is None
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_positive_assuming - RuntimeError: Set changed size during iteration
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_issue_7246 - ValueError: inconsistent assumptions Q.imaginary(x)
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_custom_AskHandler - Failed: Failed: DID NOT WARN. No warnings of type <class 'sympy.utilities.exceptions.SymPyDeprecationWarning'> was emitted. The list of emitted warnings is: [].
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_polyadic_predicate - AttributeError: 'AssumptionKeys' object has no attribute 'sexyprime'
PARALLEL FAILED sympy/assumptions/tests/test_query.py::test_issue_25221 - assert False is None
PARALLEL FAILED sympy/assumptions/tests/test_refine.py::test_Abs - assert x**2 != (x ** 2)
PARALLEL FAILED sympy/assumptions/tests/test_refine.py::test_pow1 - assert Abs(x) != Abs(x)
PARALLEL FAILED sympy/assumptions/tests/test_refine.py::test_pow2 - assert x**2 == (Abs(x) ** 2)
PARALLEL FAILED sympy/assumptions/tests/test_refine.py::test_re - ValueError: inconsistent assumptions Q.imaginary(x)
PARALLEL FAILED sympy/assumptions/tests/test_refine.py::test_im - ValueError: inconsistent assumptions Q.imaginary(x)
PARALLEL FAILED sympy/assumptions/tests/test_rel_queries.py::test_lra_satask - sympy.logic.algorithms.lra_theory.UnhandledInput: LRASolver: Q.odd(x) is an unhandled predicate
PARALLEL FAILED sympy/assumptions/tests/test_rel_queries.py::test_old_assumptions - sympy.logic.algorithms.lra_theory.UnhandledInput: LRASolver: Q.odd(x) is an unhandled predicate
PARALLEL FAILED sympy/assumptions/tests/test_rel_queries.py::test_rel_queries - assert None is False
PARALLEL FAILED sympy/assumptions/tests/test_rel_queries.py::test_all_pred - sympy.logic.algorithms.lra_theory.UnhandledInput: LRASolver: Q.odd(x) is an unhandled predicate
PARALLEL FAILED sympy/assumptions/tests/test_rel_queries.py::test_number_line_properties - assert None is True
PARALLEL FAILED sympy/assumptions/tests/test_rel_queries.py::test_equality - assert None is True
PARALLEL FAILED sympy/assumptions/tests/test_satask.py::test_satask - ValueError: Inconsistent assumptions
PARALLEL FAILED sympy/assumptions/tests/test_satask.py::test_rational_irrational - ValueError: Inconsistent assumptions
PARALLEL FAILED sympy/assumptions/tests/test_satask.py::test_even_satask - assert True is None
PARALLEL FAILED sympy/assumptions/tests/test_satask.py::test_odd_satask - assert True is None
PARALLEL FAILED sympy/assumptions/tests/test_satask.py::test_abs - assert True is None
PARALLEL FAILED sympy/assumptions/tests/test_satask.py::test_imaginary - ValueError: Inconsistent assumptions
PARALLEL FAILED sympy/calculus/tests/test_finite_diff.py::test_differentiate_finite - Failed: Failed: DID NOT WARN. No warnings of type <class 'sympy.utilities.exceptions.SymPyDeprecationWarning'> was emitted. The list of emitted warnings is: [].
PARALLEL FAILED sympy/calculus/tests/test_singularities.py::test_issue_23401 - mpmath.libmp.libhyper.NoConvergence: convergence to root failed; try n < 15 or maxsteps > 50
PARALLEL FAILED sympy/combinatorics/tests/test_free_groups.py::test_FreeGroup__getitem__ - assert <free group o...rators (y, z)> == <free group o...rators (y, z)>
PARALLEL FAILED sympy/combinatorics/tests/test_permutations.py::test_Permutation_subclassing - Failed: DID NOT RAISE <class 'TypeError'>
PARALLEL FAILED sympy/combinatorics/tests/test_permutations.py::test_deprecated_print_cyclic - Failed: Failed: DID NOT WARN. No warnings of type <class 'sympy.utilities.exceptions.SymPyDeprecationWarning'> was emitted. The list of emitted warnings is: [].
PARALLEL FAILED sympy/concrete/tests/test_guess.py::test_rationalize - AssertionError: assert -1/2 == -1/3
```

The full log for these failures is at https://gist.github.com/asmeurer/d4a53cec804cf2d75fd8bb7cce9f5126

@ngoldbaum 
