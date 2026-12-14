# 30309: Infinite loop in heurisch() with trigonometric sum denominators of degree >= 4

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30309](https://github.com/sympy/sympy/issues/30309) |
| **State** | open |
| **Labels** | `integrals.heurisch` |
| **Opened** | 2026-08-20 |
| **Updated** | 2026-12-09 |

## Body

## The problem description
When attempting to integrate expressions with trigonometric denominators containing sums of high degree powers (e.g., `1 / (1 + sin(x)**4)`, `1 / (1 + cos(x)**5)`, `1 / (1 + cos(x)**6)`), the `integrate()` function hangs indefinitely or suffers a combinatorial explosion.

### Theoretical background
The heuristic Risch integrator (`sympy/integrals/heurisch.py`) works by assuming an ansatz with unknown coefficients and setting up a large system of polynomial equations. When encountering high degree trigonometric sums in denominators, the repeated differentiation, partial fraction expansions, and polynomial GCD/factorization routines generate an exponentially growing number of terms and monomials. The underlying polynomial solvers and factorization algorithms (`sympy/polys`) then fail to terminate as they attempt to compute roots and Gröbner bases for overwhelmingly dense, high degree systems.

## Examples / Examples to reproduce
Run the following Python code (note that these are just examples of problematic expressions):

```python
from sympy import *
x = symbols('x')

integrate(1 / (1 + sin(x)**4), x) #try power 4,5,6,7,...
integrate(1 / (sin(x)**4 + 2*sin(x)**2 + 1), x) #try power 4,5,6,7,...
integrate(1 / (x + (2*sin(x)**4)), x) #try power 4,5,6,7,..
```

## Expected behavior
Instead of hanging indefinitely and freezing the CPU, the heuristic Risch algorithm should detect the high-degree trigonometric polynomial and abort gracefully. It should raise a `NotImplementedError` early in the `heurisch()` function, allowing the main `integrate()` routine to catch the exception and return an unevaluated `Integral` object.

## Proposed solution
A concise guard clause at the beginning of `heurisch()` checks if the denominator contains an `Add` with `Pow` bases of `TrigonometricFunction` and exponents `>= 4`, **while also verifying that the numerator does not contain any `TrigonometricFunction`**. 

This refinement avoids false positives on solvable expressions (where a trigonometric numerator might allow for successful substitution/simplification, allowing tests to pass) while strictly preventing combinatorial explosions on unresolvable cases. Please note that this guard clause is intended as a practical, temporary workaround to prevent infinite loops until a more robust general solution is found. Implemented and tested locally; a PR will follow shortly.

## Environment
- **SymPy version:** master
- **Python version:** 3.10
- **OS:** Manjaro Linux x86_64
- **CPU:** Intel Core i7-8750H
