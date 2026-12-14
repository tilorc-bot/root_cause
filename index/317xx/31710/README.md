# 31710: Support sparse computational basis-state mappings for quantum gates

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31710](https://github.com/sympy/sympy/issues/31710) |
| **State** | open |
| **Labels** | `Enhancement`, `physics.quantum` |
| **Opened** | 2026-12-11 |
| **Updated** | 2026-12-11 |

## Body

PR #1872 proposed specifying quantum gates directly through computational basis-state mappings rather than explicit matrices.

Although `UGate` now supports arbitrary unitary matrices, a mapping-based representation would avoid constructing exponentially large matrices when the mapping is sparse.

Such a gate should:

- Support arbitrary permutations of basis states with optional unit-modulus phase factors.
- Validate that the mapping defines a unitary transformation.
- Leave unspecified basis states unchanged.
- Apply mappings directly with `qapply`, constructing the matrix representation only when requested.

The existing quantum gate framework should be used rather than reviving the implementation in #1872.
