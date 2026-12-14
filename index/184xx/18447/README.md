# 18447: Transient test error in simplify/tests/test_hyperexpand.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18447](https://github.com/sympy/sympy/issues/18447) |
| **State** | open |
| **Labels** | `Testing`, `polys`, `simplify` |
| **Opened** | 2020-01-24 |
| **Updated** | 2020-01-25 |

## Body

Recently a commit which had nothing to do with this functionality failed for me with:
```
sympy/simplify/tests/test_hyperexpand.py:test_partial_simp
...
sympy.polys.polyerrors.PolynomialDivisionFailed: couldn't reduce degree in a polynomial division
algorithm when dividing [EX(2500), EX(0)] by [EX((29 - 420*I)*(29 + 420*I)/177241)]. This can
happen when it's not possible to detect zero in the coefficient domain. The domain of computation
is EX. You may want to use a different simplification algorithm. Note that in general it's not possible
to guarantee to detect zero in this domain.
```
Running the test again with no changes succeeded. Is this a randomized test which just happened to catch a bug or an invalid generated input?
