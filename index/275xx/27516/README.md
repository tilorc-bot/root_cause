# 27516: Improve Error Handling in pde_separate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27516](https://github.com/sympy/sympy/issues/27516) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-01-27 |
| **Updated** | 2025-01-28 |

## Body

In `sympy.solvers.pde`, when using the pde_separate function to separate variables in a partial differential equation, the function sometimes returns None without providing any error or warning.

original Issue: #26697

#### This generally happens because of three cases:

1. Dependency on Unwanted Variables: If a term in the equation depends on variables in the others list, separation is not possible.

Codebase: https://github.com/sympy/sympy/blob/092d4fd6bbe94d239d5b0d7322969e4f2fde4cdf/sympy/solvers/pde.py#L951-L960

2. Unwanted Variables in LHS: After attempting to separate the equation, if the left-hand side (lhs) still contains variables from the list of the other, separation fails.

3. Dependency in RHS: Similarly, separation fails if the right-hand side (rhs) still depends on the separable variable.

Codebase : https://github.com/sympy/sympy/blob/092d4fd6bbe94d239d5b0d7322969e4f2fde4cdf/sympy/solvers/pde.py#L968-L971

#### This can be improved by providing the adequate user-friendly error: 
- for separation impossibility 
raise SeparationError: Failed to separate term because the term contains dependencies on the other variables that prevent separation.

- For leftover dependencies in LHS or RHS:
raise SeparationError: Failed to fully separate the equation. The left-hand side or right-hand side still contains dependencies on the variables.
