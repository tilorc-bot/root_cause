# 30708: hypergeometric functions with nonpositive integer in upper and lower parameters

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30708](https://github.com/sympy/sympy/issues/30708) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-09 |
| **Updated** | 2026-10-14 |

## Body

PR #12182 raised the issue of ambiguity in evaluating hypergeometric functions when upper and lower parameters include nonpositive integers. The PR was left unmerged because cancelling common parameters and evaluating the terminating series can give different results.

SymPy already allows both interpretations in some cases:

```python
>>> hyperexpand(hyper([-1], [-1], z))
exp(z)
>>> hyperexpand(hyper([-1], [-1], z, evaluate=False))
z + 1
```

It might be worth investigating whether:

- These two interpretations are consistently handled by `hyperexpand`, `evalf`, and related routines.
- The role of `evaluate=False` should be documented more explicitly.
- Additional regression tests are needed for singular parameter combinations.
- An explicit option, analogous to mpmath's `eliminate`, would be useful.

The original PR introduced regressions, but the underlying issue deserves clarification.
