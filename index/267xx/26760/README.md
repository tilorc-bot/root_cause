# 26760: Discussion regarding using Feedback with StateSpace.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26760](https://github.com/sympy/sympy/issues/26760) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-07-02 |
| **Updated** | 2024-07-05 |

## Body

Currently `Feedback` is inherited from `TransferFunction` class. Which was changed after merging https://github.com/sympy/sympy/pull/26293.
As this PR solves the issue #26161
 
```python
class Feedback(TransferFunction):
```

For using it with `StateSpace` should I change the parent class of `Feedback` to `SISOLinearTimeInvariant` ?
