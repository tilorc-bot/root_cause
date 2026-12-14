# 30270: array_expressions: commutativity-aware simplification for sums of tensor products with explicit matrix factors

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30270](https://github.com/sympy/sympy/issues/30270) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-08-14 |
| **Updated** | 2026-08-14 |

## Body

Split out of the discussion in #30131 (idea due to @grdi1's AlgebraicTensor proposal; this issue proposes porting its simplification heuristic to `sympy.tensor.array.expressions`).

The use case (from finite noncommutative geometry / QFT, see arXiv:2511.08159): tensor products whose factors are *explicit* matrices, some with commutative symbolic entries and some whose entries are noncommutative symbols (operators). Large sums of such tensor products arise from expanding commutators like `[D, a] = D·a − a·D`, and generic term collection misses simplifications because equal terms hide behind different decompositions of the commutative factors.

PR #30131 implements an effective heuristic (`_commutativity_simplify` in its `simplify.py`) that could be ported to work on `ArrayAdd`/`ArrayTensorProduct` with explicit-array leaves:

1. For each additive term, classify each tensor slot as *commutative* (factor contains no noncommutative symbols) or *noncommutative*.
2. Decompose each commutative explicit factor into the elementary-matrix basis, `M = Σ m_ij·E_ij`, moving the symbolic entries `m_ij` out as scalar prefactors.
3. Group terms by their tuple of commutative basis factors (a hash-map, linear in the number of terms).
4. Within each group, add up the noncommutative sub-tensors (where ordinary cancellation and single-slot collection apply).
5. Recombine, extracting common commutative divisors from the surviving factors.

On the PR's worked example this reduces an expanded 18-term commutator to 8 terms. The prerequisites for a clean port are the two companion issues: scalar extraction from `ArrayTensorProduct` factors (#30268) and like-term collection in `ArrayAdd` (#30269). Step 2 also relies on explicit tensor products preserving the multiplication order of noncommutative entries, which `sympy.tensor.array.tensorproduct` already does correctly.

This should be an opt-in function (e.g. a `simplify`-registered routine or an `array_simplify` entry point), not automatic canonicalization — the basis decomposition can grow intermediate expressions before it shrinks them.

*(Disclosure: issue drafted with the assistance of Claude; behavior claims verified against master and the PR branch.)*

