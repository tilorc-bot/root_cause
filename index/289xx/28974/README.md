# 28974: sring optimization results in stricter canonicalization and downstream test changes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28974](https://github.com/sympy/sympy/issues/28974) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2026-01-19 |
| **Updated** | 2026-01-24 |

## Body

### Title

**`sring` optimization results in stricter canonicalization and downstream test changes**

### Body

**Description**
I have been working on optimizing `sring` (sparse ring construction) to avoid the overhead of `expand()` for standard inputs. The new implementation constructs the ring directly from the expression tree and falls back to the generalized method only when necessary.

**Benchmarks**
The performance improvement is significant (approx. **17x speedup** on standard polynomial inputs).

**The Issue**
The improved robustness of the sparse ring constructor causes it to more eagerly decompose expressions that the old implementation handled lazily (specifically regarding non-commutative symbols and certain complex coefficients).

This has caused failures in `polytools`, `physics.control`, and `solvers.ode` because the functions are now returning **fully expanded/simplified results** where they previously returned partially factored or unsimplified forms.

**Examples**

1. **`cancel()` with non-commutative symbols:**
* **Input:** `cancel(A*(x**2 - 1)/(x + 1))` where `A` is non-commutative.
* **Old Behavior:** `A*(x - 1)` (Lazy/Factored)
* **New Behavior:** `x*A - A` (Expanded/Canonical)
*  The new behavior correctly treats `A` and `x` as ring generators and performs the arithmetic fully.


2. **`physics.control`:**
Transfer function matrices are now returning fully expanded numerators/denominators instead of factored forms.

**Proposal**
I believe the new output is mathematically correct and represents a better canonical form for a CAS. The failures appear to be tests relying on specific implementation artifacts of the slower `sring`.

I plan to update these downstream tests to match the new, optimized output.

This is in reference to PR #28973
