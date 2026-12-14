# 31126: crt() silently accepts moduli and residues of different lengths

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31126](https://github.com/sympy/sympy/issues/31126) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-16 |
| **Updated** | 2026-11-16 |

## Body

The `crt(m, v)` function currently does not validate that the moduli and residues sequences have equal lengths.

When the sequences have different lengths, the underlying CRT calculation can silently ignore extra elements because the inputs are processed in parallel. This can produce an incorrect or misleading result instead of reporting invalid input.

For example:

```python
from sympy.ntheory.modular import crt

crt([2, 3], [1])
crt([2], [1, 2])
```

Both cases should raise a `ValueError` rather than silently accepting mismatched inputs.

The validation should apply regardless of whether `check=True` or `check=False` is used.
