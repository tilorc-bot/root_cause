# 31240: binomial_mod(-1, 1, 5) returns 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31240](https://github.com/sympy/sympy/issues/31240) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2026-11-22 |
| **Updated** | 2026-11-24 |

## Body

```python
>>> from sympy import binomial
>>> from sympy.ntheory.residue_ntheory import binomial_mod
>>> binomial_mod(-1, 1, 5)
0
>>> binomial(-1, 1) % 5
4
```

Expected `4`, since `binomial(-1, 1)` is `-1`. The documentation specifies `binomial(n, m) % k` for integer `n`. [Documentation](https://docs.sympy.org/latest/modules/ntheory.html#sympy.ntheory.residue_ntheory.binomial_mod)

The `n < 0` guard returns `0` immediately. [Source](https://github.com/sympy/sympy/blob/bcf9f79d0fa0435b853d98e405810234d3fff2ee/sympy/ntheory/residue_ntheory.py#L1903-L1911)

Reproduced on SymPy 1.14.0 and `master` at `bcf9f79`.
