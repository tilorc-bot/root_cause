# 31249: nthroot_mod can return a nonminimal root for exponent 2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31249](https://github.com/sympy/sympy/issues/31249) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2026-11-22 |
| **Updated** | 2026-12-03 |

## Body

`nthroot_mod` documents that `all_roots=False` returns the smallest root. For exponent `2`, the default call can return a larger root. 

```python
>>> from sympy.ntheory import nthroot_mod
>>> nthroot_mod(4, 2, 12)
4
>>> nthroot_mod(4, 2, 12, all_roots=True)
[2, 4, 8, 10]
```

The first call should return `2`, the smallest nonnegative solution of $x^2\equiv4\pmod{12}$.

For exponent `2`, `nthroot_mod` delegates to `sqrt_mod`, whose single-root mode only guarantees a root at most half the modulus. 

Reproduced on SymPy 1.14.0 and `master` at `bcf9f79`.
