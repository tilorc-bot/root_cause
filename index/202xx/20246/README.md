# 20246: Deprecate mdft

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20246](https://github.com/sympy/sympy/issues/20246) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `physics` |
| **Opened** | 2020-10-11 |
| **Updated** | 2022-09-13 |

## Body

There is a fully functioning `DFT` class in `matrices.expressions.fourier`, so the `mdft` method in `physics.matrices` should be deprecated.

If one would like identical behavior (an evaluated matrix), one should replace `mdft(4)` with `DFT(4).as_explicit()`.

This is the deprecation removal tracking issue.
