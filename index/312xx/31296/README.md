# 31296: sympy/ntheory, sympy/combinatorics: code review and bug hunt, 76 verified defects (factorint, coset enumeration, homomorphisms, tensor canonicalisation, permutations)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31296](https://github.com/sympy/sympy/issues/31296) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-23 |
| **Updated** | 2026-11-24 |

## Body

> **AI disclosure.** This issue text and the review behind it were produced by an AI agent (Claude Code, models Claude Opus 5.5 and Claude Fable 5.2) at the request of the account owner. Each finding was reproduced twice, first by the pass that found it and then by an independent re-run of its reproducer.

This is a code review and bug hunt of `sympy/ntheory`, `sympy/combinatorics` and `sympy/discrete`, listing **76 verified defects**: wrong factorisations and composite "prime" factors, wrong group orders and coset tables, spurious subgroups, wrong kernels and isomorphism tests, wrong tensor canonical forms, wrong elliptic-curve orders, invariants of ranks and partitions that do not hold, crashes on valid input, and hangs. It follows the reviews of `sympy/core` (#31279), `sympy/functions` (#31281), `sympy/series` + `sympy/calculus` (#31282), `sympy/simplify` (#31283), `sympy/solvers` (#31286), `sympy/integrals` (#31287), `sympy/sets` + `sympy/concrete` (#31288), `sympy/polys` (#31289), `sympy/assumptions` + `sympy/logic` (#31291) and `sympy/stats` (#31294), and leaves out what is already listed there and in #31275. It is one umbrella issue so the items can be triaged together and split out as needed.

All links and line numbers refer to commit 2542c76f56 (master, 2026-11-20). The results are with the default python ground types (no gmpy2 or python-flint), so the pure-Python code paths were the ones tested.

### Method

- The code was split into seven parts (factorisation; residues, primality and prime generation; the other ntheory modules and `sympy/discrete`; permutations and combinatorial objects; permutation groups; free and finitely presented groups, coset enumeration, homomorphisms and pc groups; tensor canonicalisation, Galois tables and Schur numbers) and each part was read in full. Hypotheses were confirmed with a minimal reproducer before being kept, and the reproducers were re-run afterwards.
- Results were compared with independent computations: brute force over small cases (all roots of congruences for moduli up to several thousand, all elements of permutation groups up to a few thousand elements, exhaustive rank/unrank checks for n ≤ 6), an independent primality test and Miller-Rabin implementation, an independent Todd-Coxeter coset enumeration, a brute-force double-coset tensor canonicaliser, a brute-force elliptic-curve group law, naive O(n²) convolutions and transforms, and OEIS values.
- About 120 hypotheses were checked and refuted; they are not listed. The core algorithms held up well in several places: `isprime` against a sieve to 10⁶ and about 95000 pseudoprime-rich candidates, roots/orders/primitive roots/`discrete_log`, every convolution and transform in `sympy/discrete`, `npartitions`, continued fractions, `pi_hex_digits`, the permutation rankings, the Galois tables of degree ≤ 6, `groups_count`, and `canonicalize` with the built-in symmetries all agreed with the independent checks.
- Each item was searched for in the existing issues and PRs. Two are already reported and are marked in the item: F2 = #27509 (stated there without a reproducer) and W10 = a comment on #19898. Open PR #27948 already fixes M1. Another 27 items have a related issue or PR, noted in the item. They are kept here so the cases can be checked when those are resolved.

### Summary

| Area | Items | Examples |
|---|---|---|
| ntheory: factor_.py, ecm.py, qs.py | 13 (F1-F13) | `factorint(n, limit=10000)` raises "is not a prime factor" depending on earlier calls; with methods disabled `factorint` returns a composite key; `factorint(Mul(-2, -3, evaluate=False), visual=True)` has value -6; `drm(10, 10)` = 10; `ecm(12)` crashes; `qs_factor(2, ...)` hangs |
| ntheory: residue_ntheory.py, primetest.py, generate.py, modular.py | 10 (M1-M10) | `discrete_log(..., order=1008)` raises `UnboundLocalError`; `nthroot_mod(0, 3, 2**36)` with `all_roots=False` does not finish; `is_nthpow_residue(a, 0, 1)` is False; `is_fermat_pseudoprime(1, 1)` is True |
| ntheory: elliptic_curve.py, egyptian_fraction.py, multinomial.py | 5 (N1-N5) | `EllipticCurve.order` leaves out the point at infinity (doctest asserts 19 instead of 20); `torsion_points` misses points; Golomb Egyptian fractions hit the recursion limit |
| combinatorics: permutations.py, partitions.py, subsets.py, prufer.py, graycode.py | 12 (P1-P12) | `Partition([1], [sqrt(2)], [2])` has an invalid RGS and rank 5 (≥ bell(3)); `p**Rational(1, 2)` is the identity; `GrayCode` equality ignores `start`; `Permutation(5).max()` crashes |
| combinatorics: perm_groups.py, util.py | 9 (G1-G9) | `strong_presentation()` of S3 has order 2 after `coset_transversal`; `polycyclic_group()` raises `KeyError` for S4 and some solvable groups; `schreier_sims_random()` crashes for `CyclicGroup(5)` |
| combinatorics: coset_table.py, fp_groups.py, free_groups.py, homomorphisms.py, pc_groups.py | 16 (W1-W17, without W14) | Felsch coset enumeration gives 3 cosets for a trivial group; `low_index_subgroups` returns spurious subgroups; kernels into an FpGroup are wrong; `is_isomorphic(G, G)` is False; pc `collected_word` wrong for S4; `FpGroup.order()` recurses forever or hangs |
| combinatorics: tensor_can.py, schur_number.py, testutil.py | 11 (T1-T11) | `canonicalize` with a valid user-supplied BSGS misses tensors that vanish and gives equal tensors different canonical forms; `schur_partition(2)` is not sum-free; the test oracle `graph_certificate` gives a triangle and a path the same certificate |

W14 (`polycyclic_group` crashing, found from the fp-groups side) was merged into G3.

Each item gives the location, a severity label, a reproducer with the output it produced, the expected result and how it was checked, and the root cause when identified. The items are in the comments below, one collapsible block per item:

- [Comment 1](https://github.com/sympy/sympy/issues/31296#issuecomment-7117096015): F1-P12 (ntheory: factor_.py, ecm.py, qs.py; ntheory: residue_ntheory.py, primetest.py, generate.py, modular.py; ntheory: elliptic_curve.py, egyptian_fraction.py, multinomial.py (and sympy/discrete); combinatorics: permutations.py, partitions.py, subsets.py, prufer.py, graycode.py)
- [Comment 2](https://github.com/sympy/sympy/issues/31296#issuecomment-7117097409): G1-T11 (combinatorics: perm_groups.py, util.py; combinatorics: coset_table.py, fp_groups.py, free_groups.py, homomorphisms.py, pc_groups.py; combinatorics: tensor_can.py, schur_number.py, testutil.py)

