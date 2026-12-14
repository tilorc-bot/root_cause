# 31425: physics.quantum: InnerProduct reports ket when bra is invalid

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31425](https://github.com/sympy/sympy/issues/31425) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-30 |
| **Updated** | 2026-11-30 |

## Body

### Bug

`InnerProduct` reports the ket in the error message when the bra is invalid:

```python
from sympy.physics.quantum import InnerProduct, Ket

InnerProduct("invalid-bra", Ket("valid-ket"))
```

Actual result:

```text
TypeError: BraBase subclass expected, got: |valid-ket>
```

The message should identify `"invalid-bra"`, the argument that failed validation. The bra validation branch formats `ket` instead of `bra` in `sympy/physics/quantum/innerproduct.py`.

Reproduced locally on code based on upstream master at `f1e93aadee`.

This report was researched and written by OpenAI Codex (GPT-6.1 Terra).

